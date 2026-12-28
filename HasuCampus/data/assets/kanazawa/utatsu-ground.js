// Miharashidai. Keep the four original Blender grids and all their interior
// triangles. Join their open perimeter to the exact decoded GSI cell edges.
// All distances, including the signed distance to the path, are in metres.
const clamp=t=>Math.min(1,Math.max(0,t));
const mix=(a,b,t)=>a+(b-a)*t;
function ease(a,b,x){
 const t=clamp((x-a)/(b-a));
 return t*t*(3-2*t);
}

function surveyed(grid){
 const xs=new Set(),zs=new Set();
 for(let i=0;i<grid.length;i+=3){xs.add(grid[i]);zs.add(grid[i+2]);}
 const x=Float32Array.from(xs).sort(),z=Float32Array.from(zs).sort();
 const w=x.length,h=z.length;
 if(w<3||h<3)throw Error("Missing lookout surround");
 const y=new Float32Array(w*h).fill(NaN);
 for(let i=0;i<grid.length;i+=3){
  const k=z.indexOf(grid[i+2])*w+x.indexOf(grid[i]);
  if(Number.isFinite(y[k])&&y[k]!==grid[i+1])throw Error("Split elevation tile");
  y[k]=grid[i+1];
 }
 if(y.includes(NaN))throw Error("Incomplete lookout surround");
 // Relax the old abrupt cut for the level platform, preserving the survey
 // on the outside row exactly. Samples change spacing beyond 14 metres.
 const copy=y.slice();
 for(let step=0;step<3;step++){
  copy.set(y);
  for(let j=1;j<h-1;j++)for(let i=1;i<w-1;i++){
   const k=j*w+i;
   const row=mix(copy[k-1],copy[k+1],(x[i]-x[i-1])/(x[i+1]-x[i-1]));
   const col=mix(copy[k-w],copy[k+w],(z[j]-z[j-1])/(z[j+1]-z[j-1]));
   y[k]=.4*copy[k]+.3*(row+col);
  }
 }
 function cell(a,p){
  let i=0,j=a.length-1;
  while(j-i>1){
   const m=(i+j)>>1;
   if(p>=a[m])i=m;else j=m;
  }
  return i;
 }
 function height(a,b){
  const i=cell(x,a),j=cell(z,b),k=j*w+i;
  const u=(a-x[i])/(x[i+1]-x[i]),v=(b-z[j])/(z[j+1]-z[j]);
  return mix(mix(y[k],y[k+1],u),mix(y[k+w],y[k+w+1],u),v);
 }
 return {x,z,y,w,h,height};
}

// Use an orthonormal frame at the end of the imported clay strip. Sample
// the continuation along that frame so its width and both lips agree at s=0.
function trail(p,cols,right){
 const sign=right?1:-1;
 const a=right?cols-1:0,b=p.length-3*cols+a*3;
 const x0=p[3*a],z0=p[3*a+2],x1=p[b],z1=p[b+2];
 const length=Math.hypot(x1-x0,z1-z0);
 const tx=(x1-x0)/length,tz=(z1-z0)/length;
 const cx=(x0+x1)*.5,cz=(z0+z1)*.5;
 const ax=sign*tz,az=-sign*tx;
 const x=right?[cx,4.96,5.94,6.61]:[cx,-5.14,-8.1,-11.38];
 const z=right?[cz,3.006,7.93,10.21]:[cz,5.97,7.96,9.855];
 const curve=(v,t,u)=>v[0]*u*u*u+3*v[1]*t*u*u+3*v[2]*t*t*u+v[3]*t*t*t;
 const steps=96,S=new Float32Array(steps+1),L=S.slice(),W=S.slice();
 for(let i=0;i<=steps;i++){
  const t=i/steps,u=1-t;
  const dx=curve(x,t,u)-cx,dz=curve(z,t,u)-cz;
  S[i]=dx*ax+dz*az;L[i]=dx*tx+dz*tz;
  W[i]=mix(.5*length,right?.69:.86,ease(0,.96,t));
 }
 return (x,z)=>{
  const dx=x-cx,dz=z-cz,d=dx*ax+dz*az,side=dx*tx+dz*tz;
  let i=0,j=steps;
  while(j-i>1){
   const m=(i+j)>>1;
   if(S[m]<=d)i=m;else j=m;
  }
  const u=(d-S[i])/(S[j]-S[i]),slope=(L[j]-L[i])/(S[j]-S[i]);
  const scale=mix(1,Math.sqrt(1+slope*slope),ease(0,.47,d));
  return mix(W[i],W[j],clamp(u))-Math.abs(side-mix(L[i],L[j],u))/scale;
 };
}

// Each row runs between the same pair of survey corners. Zip the two rows
// in order, even where their vertex counts differ. No skirts or T-junctions.
function stitch(a,b,ix){
 let i=0,j=0;
 while(i+1<a.length||j+1<b.length){
  if(j+1===b.length||i+1<a.length&&a[i+1].t-b[j].t<b[j+1].t-a[i].t){
   ix.push(a[i].id,a[i+1].id,b[j].id);i++;
  }else{
   ix.push(a[i].id,b[j+1].id,b[j].id);j++;
  }
 }
}

export function summitCore(meshes,more=0,extra=0){
 const strip=id=>meshes.find(m=>m.id===id);
 const course=strip(18),cols=course?.ix[1];
 const parts=[strip(19),strip(16),course,strip(17)];
 const rows=m=>m.position.length/(3*cols);
 if(!(cols>1)||!parts.every(m=>m&&Number.isInteger(rows(m))&&rows(m)>1&&m.ix.length===6*(cols-1)*(rows(m)-1)))
  throw Error("Changed lookout topology");
 const pathFirst=rows(parts[0])+rows(parts[1])-2;
 const pathLast=pathFirst+rows(course)-1;
 const bottom=pathLast+rows(parts[3])-1;
 const size=(bottom+1)*cols;
 const pos=new Float32Array((size+more)*3),tone=new Float32Array((size+more)*4);
 const core=new Uint32Array(6*bottom*(cols-1)+extra);
 // Weld the repeated row of each separately quantised material. Keep the
 // original diagonals (including the reversed slope below the railing).
 let base=0,t=0;
 for(const m of parts){
  const rear=rows(m)-1;
  for(let i=0;i<m.position.length/3;i++){
   const v=m.id===19?(rear-Math.floor(i/cols))*cols+i%cols:base+i;
   const j=i*3,k=v*3;
   pos[k]=m.position[j];pos[k+1]=m.position[j+1];pos[k+2]=m.position[j+2];
   tone[v*4]=m.parkTone[i*4];tone[v*4+1]=m.parkTone[i*4+1];tone[v*4+2]=m.parkTone[i*4+2];
  }
  for(const i of m.ix)core[t++]=m.id===19?(rear-Math.floor(i/cols))*cols+i%cols:base+i;
  base+=rear*cols;
 }
 const rim=rows(parts[0])-1;
 return {pos,tone,core,course,cols,size,rim,pathFirst,pathLast,bottom};
}

export function joinSummit(meshes,grid,curb){
 const survey=surveyed(grid);
 function terrain(x,z){
  const y=survey.height(x,z);
  // The sill continues past the end of the original lawn on the west.
  // Hold the ground at its foot, easing back to the bank outside the rail.
  const t=clamp((x+10.5)*8/(curb.length-1))*(curb.length-1);
  const i=Math.min(curb.length-2,Math.floor(t));
  const back=z-mix(curb[i],curb[i+1],t-i);
  const lip=ease(-12.6,-10.4,x)*(1-ease(4.9,6.4,x))*ease(-1.73,-.03,back)*(1-ease(.07,1.28,back));
  return mix(y,-.006,lip);
 }
 const {pos,tone,core,course,cols,size,rim,pathFirst,pathLast,bottom}=summitCore(meshes);
 const left=trail(course.position,cols,false),right=trail(course.position,cols,true);
 // The old surveyed tabletop hid most of the downhill bank. Retain the
 // visible envelope, easing down from the sill without exposing buried faces.
 for(let row=0;row<=bottom;row++)for(let i=0;i<cols;i++){
  const v=row*cols+i,k=3*v,x=pos[k],z=pos[k+2];
  if(row<rim){
   const j=3*(rim*cols+i);
   const reach=Math.hypot(x-pos[j],z-pos[j+2]);
   pos[k+1]=Math.max(pos[k+1],terrain(x,z)*ease(.11,1.8,reach));
  }
  const inner=row>=pathFirst&&row<=pathLast;
  const j=3*((row<(pathFirst+pathLast)*.5?pathFirst:pathLast)*cols+i);
  const d=Math.min(.26,Math.hypot(x-pos[j],z-pos[j+2]));
  tone[v*4+3]=1+(inner?d:-d);
 }
 const corners=[0,cols-1,size-1,size-cols];
 const dx=[1,cols,-1,-cols];
 const start=corners.map((v,e)=>{
  const step=dx[e],n=(corners[(e+1)%4]-v)/step,key=e%2?2:0;
  const a=pos[3*v+key],b=pos[3*(v+step*n)+key];
  return Array.from({length:n+1},(_,i)=>{
   const id=v+i*step;
   return {id,t:(pos[3*id+key]-a)/(b-a)};
  });
 });
 const {x:xs,z:zs,y:ys,w,h}=survey;
 const outer=[0,w-1,w*h-1,(h-1)*w];
 const offsets=[1,w,-1,-w];
 const xAt=i=>xs[i%w],zAt=i=>zs[Math.floor(i/w)];
 const extra=[],pigments=[],triangles=[];
 let last=start;
 // Dense at the grass edge, progressively coarser on the surveyed slope.
 const bands=76;
 for(let band=1;band<=bands;band++){
  const f=band/bands,r=.26*f+.74*f*f;
  const outermost=band===bands;
  const next=[[],[],[],[]];
  for(let e=0;e<4;e++){
   const l=(e+1)%4,a=corners[e],b=corners[l],c=outer[e],d=outer[l];
   const ax=mix(pos[3*a],xAt(c),r),az=mix(pos[3*a+2],zAt(c),r);
   const bx=mix(pos[3*b],xAt(d),r),bz=mix(pos[3*b+2],zAt(d),r);
   const length=Math.hypot(ax-bx,az-bz);
   const steps=outermost?(e%2?h:w)-1:Math.ceil(length/(.042+.086*f+.31*r*r));
   const border=start[e];
   let closest=0;
   for(let j=0;j<steps;j++){
    const sample=c+j*offsets[e];
    const x=outermost?xAt(sample):mix(ax,bx,j/steps);
    const z=outermost?zAt(sample):mix(az,bz,j/steps);
    const u=outermost?(e%2?(z-az)/(bz-az):(x-ax)/(bx-ax)):j/steps;
    while(closest<border.length-2&&border[closest+1].t<u)closest++;
    const lo=border[closest],hi=border[closest+1];
    const v=(u-lo.t)/(hi.t-lo.t);
    const boundary=k=>mix(pos[3*lo.id+k],pos[3*hi.id+k],v);
    const reach=Math.hypot(x-boundary(0),z-boundary(2));
    const trailDist=(x<0?left:right)(x,z);
    const wear=ease(0,.12,trailDist)*(1-ease(.72,1,r));
    const ground=terrain(x,z)-.016*wear;
    const y=outermost?ys[sample]:mix(boundary(1),ground,ease(0,1.16,reach));
    const id=size+extra.length/3;
    extra.push(x,y,z);
    const blend=ease(0,.88,reach);
    for(let k=0;k<3;k++){
     const near=mix(tone[lo.id*4+k],tone[hi.id*4+k],v);
     pigments.push(mix(near,k===0?.43:k===1?.34:.062,blend));
    }
    pigments.push(1+Math.max(-.26,Math.min(.26,trailDist)));
    next[e].push({id,t:u});
   }
  }
  for(let e=0;e<4;e++){
   next[e].push({id:next[(e+1)%4][0].id,t:1});
   stitch(last[e],next[e],triangles);
  }
  last=next;
 }
 function concat(a,b){
  const out=new a.constructor(a.length+b.length);
  out.set(a);out.set(b,a.length);return out;
 }
 return {position:concat(pos,extra),parkTone:concat(tone,pigments),ix:concat(core,triangles)};
}

// Feet and the step sound use the exact same triangles as DXR. The same
// index builder serves offline cooking and visits without a valid cache.
const scale=8,w=22*scale,h=20*scale;
const X=x=>Math.floor((x+13)*scale),Z=z=>Math.floor((z+7)*scale);
export function groundIndex({position:p,ix}){
 const start=new Uint32Array(w*h+1);
 let entries;
 function fill(){
  for(let j=0;j<ix.length;j+=3){
   const a=ix[j]*3,b=ix[j+1]*3,c=ix[j+2]*3;
   const x0=Math.max(0,X(Math.min(p[a],p[b],p[c]))),x1=Math.min(w-1,X(Math.max(p[a],p[b],p[c])));
   const z0=Math.max(0,Z(Math.min(p[a+2],p[b+2],p[c+2]))),z1=Math.min(h-1,Z(Math.max(p[a+2],p[b+2],p[c+2])));
   for(let z=z0;z<=z1;z++)for(let x=x0;x<=x1;x++){
    const k=z*w+x;
    if(entries)entries[--start[k]]=j;
    else start[k]++;
   }
  }
 }
 fill();
 for(let i=1;i<start.length;i++)start[i]+=start[i-1];
 entries=new Uint32Array(start[w*h]);fill();
 return {start,entries};
}

export function groundProbe(patch,index=groundIndex(patch)){
 const {position:p,ix,parkTone:q}=patch,{start,entries}=index;
 return function sample(x,z,material=false){
  const i=X(x),j=Z(z);
  if(i<0||j<0||i>=w||j>=h)return null;
  const k=j*w+i;
  for(let s=start[k];s<start[k+1];s++){
   const at=entries[s],a=ix[at],b=ix[at+1],c=ix[at+2];
   const u=x-p[3*a],v=z-p[3*a+2];
   const bx=p[3*b]-p[3*a],bz=p[3*b+2]-p[3*a+2];
   const cx=p[3*c]-p[3*a],cz=p[3*c+2]-p[3*a+2];
   const det=bx*cz-bz*cx;
   if(Math.abs(det)<1e-12)continue;
   const B=(u*cz-v*cx)/det,C=(v*bx-u*bz)/det,A=1-B-C;
   if(Math.min(A,B,C)<-1e-7)continue;
   return material?A*q[4*a+3]+B*q[4*b+3]+C*q[4*c+3]-1:
    A*p[3*a+1]+B*p[3*b+1]+C*p[3*c+1];
  }
  return null;
 };
}

// Project actual feet and overhangs onto a 32 samples/metre XZ patch.
// Red is the narrow contact at plinths and the sill. Green is soft sky
// occlusion below the boards and plaque, not a second directional shadow.
const fixtures=[3,4,6,7,8,9,10];
export function groundShade({meshes}){
 const W=512,H=256,N=W*H;
 const bottom=new Float32Array(N),cover=new Float32Array(N);
 for(const id of fixtures){
  const {position:p,ix}=meshes.find(m=>m.id===id);
  for(let i=0;i<ix.length;i+=3){
   const a=ix[i]*3,b=ix[i+1]*3,c=ix[i+2]*3;
   const ax=(p[a]+11)*32-.5,az=(p[a+2]+4.5)*32-.5;
   const bx=(p[b]-p[a])*32,bz=(p[b+2]-p[a+2])*32;
   const cx=(p[c]-p[a])*32,cz=(p[c+2]-p[a+2])*32;
   const det=bx*cz-bz*cx;
   if(Math.abs(det)<1e-8)continue;
   const x0=Math.max(0,Math.ceil(ax+Math.min(0,bx,cx))),x1=Math.min(W-1,ax+Math.max(0,bx,cx));
   const z0=Math.max(0,Math.ceil(az+Math.min(0,bz,cz))),z1=Math.min(H-1,az+Math.max(0,bz,cz));
   for(let z=z0;z<=z1;z++)for(let x=x0;x<=x1;x++){
    const u=((x-ax)*cz-(z-az)*cx)/det,v=((z-az)*bx-(x-ax)*bz)/det;
    if(Math.min(u,v,1-u-v)<-1e-7)continue;
    const y=p[a+1]+(p[b+1]-p[a+1])*u+(p[c+1]-p[a+1])*v;
    const j=z*W+x;
    if(y<=.078)bottom[j]=1;
    cover[j]=Math.max(cover[j],1-.58*ease(.18,1.12,y));
   }
  }
 }
 // Two box passes per axis. Integer output makes the atlas reproducible.
 const out=new Uint8Array(N*4),tmp=new Float32Array(N);
 function blur(a,b,r,lines,n,s,t){
  for(let j=0;j<lines;j++){
   let sum=0;
   for(let i=-r,k=j*t;i<n;i++){
    if(i+r<n)sum+=a[k+(i+r)*s];
    if(i>r)sum-=a[k+(i-r-1)*s];
    if(i>=0)b[k+i*s]=sum/(2*r+1);
   }
  }
 }
 for(const [field,r,channel] of [[bottom,2,0],[cover,7,1]]){
  for(let pass=0;pass<2;pass++){
   blur(field,tmp,r,H,W,1,W);blur(tmp,field,r,W,H,W,1);
  }
  for(let i=0;i<N;i++)out[i*4+channel]=Math.round(255*field[i]);
 }
 return out;
}

// UTS1, little endian. Only derived data is stored. For the four original
// grids we inherit xyz, RGB and diagonals, except the bank heights below
// the rail. Bump this version if seating, stitching or wind bounds change.
export const fitVersion=2;
export function fitHash(a,h=2166136261){
 const n=a.byteLength>>>2,v=new Uint32Array(a.buffer,a.byteOffset,n);
 h=Math.imul(h^a.byteLength,16777619);
 for(let i=0;i<n;i++)h=Math.imul(h^v[i],16777619);
 if(a.byteLength&3){
  const b=new Uint8Array(a.buffer,a.byteOffset+4*n,a.byteLength&3);
  for(let i=0;i<b.length;i++)h=Math.imul(h^b[i],16777619);
 }
 return h>>>0;
}
export function fitKey({meshes,curb},survey,herbs){
 let key=fitHash(new Float64Array(curb));
 const add=a=>{key=fitHash(a,key);};
 add(survey);
 for(const id of [...fixtures,16,17,18,19,20,21]){
  const m=meshes.find(t=>t.id===id);
  add(m.position);add(m.ix);
  if(id>=16&&id<=19)add(m.parkTone);
 }
 for(const {attributes:{position,uv,ink},index} of herbs){
  add(position.array);add(uv.array);add(ink.array);add(index.array);
 }
 return key;
}

// Reject stale, partial or malformed caches before modifying any scene
// objects. The fallback uses exactly the same builders as the offline pass.
export function openFit(bytes,source,survey,herbs,batch){
 if(!bytes||bytes.byteLength<32||bytes.byteLength>32*1024*1024)return null;
 try{
  const words=new Uint32Array(bytes),b=new Uint8Array(bytes);
  const [magic,version,key,checksum,more,extra,items,spans]=words;
  if(magic!==0x31535455||version!==fitVersion||fitHash(words.subarray(4))!==checksum||
     key!==fitKey(source,survey,herbs))return null;
  function check(ok){if(!ok)throw Error("Invalid Utatsu fit");}
  const count=herbs.reduce((n,g)=>n+g.attributes.position.count,0);
  check(more>0&&more<=250000&&extra%3===0&&extra<=1500000&&items<=3000000&&spans>0&&spans<=count);
  let at=32;
  // Channel-separated byte planes let gzip exploit repeated mantissas
  // and short index deltas. Restore the exact float bits, no requantising.
  function plane(n,out,base=0,stride=1,delta=false){
   check(at+4*n<=b.length);
   let prev=0;
   for(let i=0,j=base;i<n;i++,j+=stride){
    const k=at+i,v=b[k]|b[k+n]<<8|b[k+2*n]<<16|b[k+3*n]<<24;
    out[j]=delta?(prev=prev+v|0):v;
   }
   at+=4*n;
  }
  function floats(a,channels,start=0,n=a.length/channels-start,cols=channels){
   const dest=new Uint32Array(a.buffer);
   for(let j=0;j<cols;j++)plane(n,dest,channels*start+j,channels);
  }
  function list(n){
   const r=new Uint32Array(n);
   plane(n,r,0,1,true);return r;
  }
  const {pos,tone,core,size,cols,rim}=summitCore(source.meshes,more,extra);
  plane(cols*rim,new Uint32Array(pos.buffer),1,3);
  plane(size,new Uint32Array(tone.buffer),3,4);
  floats(pos,3,size);floats(tone,4,size);
  plane(extra,core,core.length-extra,1,true);
  const normal=new Float32Array(pos.length);floats(normal,3);
  const start=list(w*h+1),entries=list(items);
  check(start[0]===0&&start[w*h]===items);
  for(let i=1;i<start.length;i++)check(start[i]>=start[i-1]);
  for(let i=0;i<entries.length;i++)check(entries[i]<core.length&&entries[i]%3===0);
  const counts=new Uint32Array(spans),shift=new Float32Array(spans*3);
  plane(spans,counts);floats(shift,3);
  let total=0;
  for(let i=0;i<spans;i++){check(counts[i]>0);total+=counts[i];}
  check(total===count);
  const patch={position:pos,parkTone:tone,ix:core};
  // One cell id per triangle, not another copy of all three index buffers.
  // Stable counting order preserves alpha ties and native draw ranges.
  const draws={};
  for(const id of [0,20,21]){
   const {ix}=id===0?patch:source.meshes.find(m=>m.id===id);
   const cells=words[at/4];at+=4;
   check(cells>0&&cells<=65535);
   const boxes=new Float32Array(cells*6);floats(boxes,6);
   const offsets=list(cells+1);
   check(!offsets[0]&&offsets[cells]===ix.length);
   const bucket=new Uint16Array(bytes,at,ix.length/3);
   at=(at+bucket.byteLength+3)&~3;
   if(!batch)continue;
   const head=offsets.slice(),out=new ix.constructor(ix.length);
   for(let t=0,i=0;i<ix.length;i+=3,t++){
    const j=bucket[t],k=head[j];
    head[j]+=3;out[k]=ix[i];out[k+1]=ix[i+1];out[k+2]=ix[i+2];
   }
   for(let j=0;j<cells;j++)check(head[j]===offsets[j+1]);
   draws[id]={ix:out,runs:{offsets,boxes,pad:.10}};
  }
  check(at+512*256*4===b.length);
  const shade=b.slice(at);
  return {patch,normal,shade,index:{start,entries},seats:{counts,shift},draws};
 }catch{return null;}
}
