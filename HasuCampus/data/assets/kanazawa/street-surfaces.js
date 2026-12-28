// Bind existing shop lettering to the actual linen in memory. The packed
// batches, disk mesh, draw ordering and the shared 4096px sign atlas stay intact.
// A complete curtain can span two culling boxes, so join the *analysis* nodes
// across exact boundary copies without welding any render vertices.
function panelSets(parts){
 let n=0;
 for(const part of parts){part.first=n;n+=part.attrs.position.length/3;}
 const root=new Int32Array(n),seams=parts.length>1?new Map():null;
 function parent(i){
  while(i!==root[i]){root[i]=root[root[i]];i=root[i];}
  return i;
 }
 for(const part of parts){
  const {attrs:{position:p},index,first,bounds}=part;
  // Only boundary copies in the overlap of two batch bounds can be equal.
  const overlaps=[];
  for(const {bounds:b} of parts){
   if(b===bounds)continue;
   const x=Math.max(b[0],bounds[0]),z=Math.max(b[2],bounds[2]);
   const X=Math.min(b[3],bounds[3]),Z=Math.min(b[5],bounds[5]);
   if(X>=x&&Z>=z)overlaps.push([x,z,X,Z]);
  }
  const bits=new Int32Array(p.buffer,p.byteOffset,p.length);
  for(let j=0;j<p.length;j+=3){
   const i=first+j/3;
   root[i]=i;
   if(!seams)continue;
   let matched=false;
   for(let k=0;k<overlaps.length;k++){
    const b=overlaps[k];
    if(p[j]>=b[0]&&p[j]<=b[2]&&p[j+2]>=b[1]&&p[j+2]<=b[3]){matched=true;break;}
   }
   if(!matched)continue;
   const key=Math.imul(bits[j],73856093)^Math.imul(bits[j+1],19349663)^Math.imul(bits[j+2],83492791);
   const old=seams.get(key);
   if(old&&p[j]===old.p[old.j]&&p[j+1]===old.p[old.j+1]&&p[j+2]===old.p[old.j+2])root[i]=old.i;
   else seams.set(key,{p,j,i});
  }
  for(let j=0;j<index.length;j+=3){
   const i=parent(index[j]+first);
   root[parent(index[j+1]+first)]=i;
   root[parent(index[j+2]+first)]=i;
  }
 }
 const panels=new Map();
 for(const {attrs:a,first} of parts){
  const n=a.position.length/3;
  for(const key of ["hems","mark0","mark1","glyph0","glyph1"])a[key]=new Float32Array(n*3);
  for(let j=0;j<n;j++){
   const id=parent(first+j);
   let panel=panels.get(id);
   if(!panel){panel={vertices:[],letters:[]};panels.set(id,panel);}
   panel.vertices.push({a,j});
  }
 }
 const cloth=[];
 for(const panel of panels.values()){
  const verts=panel.vertices,n=verts.length;
  if(n<8)continue;  // the small fixed paper crimps on glass bells
  let x=0,z=0,minY=1e7,maxY=-1e7,maxWeight=0,uvMax=0;
  for(const {a,j} of verts){
   const p=a.position,i=3*j;
   x+=p[i];z+=p[i+2];maxWeight=Math.max(maxWeight,a.detail[2*j]);
   minY=Math.min(minY,p[i+1]);maxY=Math.max(maxY,p[i+1]);
   uvMax=Math.max(uvMax,a.uv[2*j+1]);
  }
  x/=n;z/=n;
  let u=0,v=0;
  for(const {a,j} of verts){
   const t=a.uv[j*2]-.5;
   u+=t*(a.position[3*j]-x);v+=t*(a.position[3*j+2]-z);
  }
  const scale=Math.max(.000001,Math.sqrt(u*u+v*v));
  u/=scale;v/=scale;
  let w=0;
  for(const {a,j} of verts){
   w=Math.max(w,Math.abs(u*(a.position[3*j]-x)+v*(a.position[3*j+2]-z)));
  }
  Object.assign(panel,{x,z,y:(maxY+minY)*.5,u,v,w,h:(maxY-minY)*.5,maxWeight,side:uvMax>1.1,applique:uvMax<.98});
  cloth.push(panel);
 }
 return cloth;
}

// Project each upright sign from its original front plane. Only accept a sign
// entirely on one panel and near its surface. Use the original UV corners to
// keep signs on mirrored shop fronts readable. Some shops use two inscriptions.
function dyeSigns(panelList,prints){
 const near=new Map();
 for(const cloth of panelList){
  if(cloth.h<.071||cloth.w<.035)continue;
  const r=cloth.w+.136;
  for(let x=Math.floor(cloth.x-r);x<=Math.floor(cloth.x+r);x++){
   for(let z=Math.floor(cloth.z-r);z<=Math.floor(cloth.z+r);z++){
    const k=4096*x+z;
    if(!near.has(k))near.set(k,[]);
    near.get(k).push(cloth);
   }
  }
 }
 for(const {pack,ch} of prints){
  const {position:p,normal,ink,uv}=pack.attrs;
  let take;
  // Dynamic lettering is never multi-drawn. Do not touch unknown encodings.
  if(ch.boxes||ch.start||ch.count!==pack.index.length||p.length%12)continue;
  for(let i=0;i<p.length;i+=12){
   const j=i/3;
   if(ink[j*4+3]!==15||Math.abs(normal[i+1])>2)continue;
   const dx=p[i+3]-p[i],dz=p[i+5]-p[i+2];
   const w=Math.sqrt(dx*dx+dz*dz),h=p[i+7]-p[i+1];
   if(w<.027||h<.054||Math.abs(p[i+4]-p[i+1])>.003)continue;
   const x=p[i]+dx*.5,y=p[i+1]+h*.5,z=p[i+2]+dz*.5;
   const candidates=near.get(4096*Math.floor(x)+Math.floor(z));
   if(!candidates)continue;
   let best,score=1e4;
   for(const cloth of candidates){
    if(cloth.letters.length>=2)continue;
    if(Math.abs(y-cloth.y)+.5*h>cloth.h+.009)continue;
    const a=x-cloth.x,b=z-cloth.z;
    if(Math.abs(a)+Math.abs(b)>cloth.w*1.5+.15)continue;
    const depth=a*normal[i]/127+b*normal[i+2]/127;
    if(depth<.005||depth>.128)continue;
    if(Math.abs(dx*cloth.u+dz*cloth.v)<w*.987)continue;
    const offset=Math.abs(a*dx+b*dz)/w;
    if(offset+w*.5>cloth.w+.012)continue;
    const s=depth+offset+Math.abs(y-cloth.y);
    if(s<score){best=cloth;score=s;}
   }
   if(!best)continue;
   const u=uv[2*j],v=uv[2*j+5];
   const width=Math.round(Math.abs(uv[2*j+2]-u)*4096);
   const height=Math.round(Math.abs(uv[2*j+1]-v)*4096);
   const color=ink[j*4]*65536+ink[j*4+1]*256+ink[j*4+2];
   const label={x,y,z,dx:dx/(w*w),dz:dz/(w*w),h,flip:uv[2*j+2]<u,
                u:Math.min(u,uv[2*j+2]),v,width,height,color};
   best.letters.push(label);
   // Keep a print-only chunk untouched when it has no lettering on cloth.
   if(!take)take=new Uint8Array(p.length/3);
   take.fill(1,j,j+4);
  }
  if(!take)continue;
  let next=0;
  const ix=pack.index;
  for(let t=0;t<ix.length;t+=3){
   if(take[ix[t]])continue;
   ix[next++]=ix[t];ix[next++]=ix[t+1];ix[next++]=ix[t+2];
  }
  if(next<ix.length){
   pack.index=ix.slice(0,next);
   ch.count=next;
  }
 }
}

function bindLinen(packet){
 const parts=[],prints=[];
 for(const ch of packet.chunks){
  const pack=packet.packs[ch.pack];
  if(ch.group==="cloth")parts.push({attrs:pack.attrs,index:pack.index,bounds:ch.bounds});
  if(ch.group==="print")prints.push({pack,ch});
 }
 if(!parts.length)return [];
 const cloth=panelSets(parts);
 dyeSigns(cloth,prints);
 for(const panel of cloth){
  let support=panel;
  // The stitched hems and sewn-on crest share the wind field of their backing.
  if(panel.h<.071||panel.applique){
   let best=1e6;
   for(const q of cloth){
    if(q.h<.1||q.h<=panel.h||Math.abs(q.y-panel.y)>q.h+.021)continue;
    const d=(q.x-panel.x)**2+(q.z-panel.z)**2;
    if(d<.009&&d<best){support=q;best=d;}
   }
  }
  for(const {a,j} of panel.vertices){
   const p=a.position,i=3*j;
   let t=a.detail[2*j]/Math.max(1,support.maxWeight);
   if(panel.side){
    // The long roadside banners are secured at the pole and along the top.
    t*=Math.min(1,Math.max(0,(panel.y+panel.h-p[i+1])*3.5));
   }
   if(packet.meta.key==="ritsuka")t*=Math.max(0,4*(1-t)*t); // weighted lower piping
   a.hems[i]=-support.v;a.hems[i+1]=support.u;a.hems[i+2]=t;
   for(let k=0;k<panel.letters.length;k++){
    const m=panel.letters[k],mark=k?a.mark1:a.mark0,glyph=k?a.glyph1:a.glyph0;
    const u=(p[i]-m.x)*m.dx+(p[i+2]-m.z)*m.dz;
    mark[i]=.5+(m.flip?-u:u);mark[i+1]=.5-(p[i+1]-m.y)/m.h;
    mark[i+2]=m.color;
    glyph[i]=m.u;glyph[i+1]=m.v;glyph[i+2]=m.width+4096*m.height;
   }
  }
 }
 return cloth;
}

// At four corner samples the baked ambient term has no way to follow a
// bowl foot in the middle of a long table. Build a small world-locked mask
// once, from the actual, already unpacked receiver planes and small objects.
// Never infer a round shadow from a camera pose or sample the screen buffer.
const workrooms=new Set((
 "akaneya chaya fushin hachiban hakuro hamazuru hirai kanazawaya katani koya kurumi "+
 "maki masuho moromi murakami nazoya nishi omicho ootsuka oshizushi ritsuka teraoka "+
 "toan ukeian yanagi yaoyorozu yuzen").split(" "));
// The fragment shader uses the same list as the CPU height atlas.
export const metalTop=7;
export const contactKinds=Object.freeze([1,metalTop,11,25,58,59,75,76,77,79,81]);
const tops=new Uint8Array(256);
for(const k of contactKinds)tops[k]=1;

function workAreas(meta){
 if(!workrooms.has(meta.key))return [];
 // The two shops in the market can be far apart. Give each a separate
 // rectangle so no atlas space is spent on the covered street between them.
 if(meta.key==="omicho"){
  // Broad rain volumes also cover the alleys and staircases. Limit the
  // contact atlas to the two transformed shop footprints, on their own floors.
  const shops=[];
  for(const [name,w,d] of [["maki",7.226,6.972],["hirai",8.754,12.36]]){
   const origin=meta.shopOrigins?.[name];
   if(!origin)continue;
   const [x,y,z,yaw]=origin,c=Math.abs(Math.cos(yaw)),s=Math.abs(Math.sin(yaw));
   const dx=(w*c+d*s)*.5+.03,dz=(w*s+d*c)*.5+.03;
   shops.push([x-dx,y-.128,z-dz,x+dx,y+3,z+dz]);
  }
  return shops;
 }
 // The rotated Togi dining room crosses seven of the thin interior slices.
 // Bounds cover the cafe() tables and serving counter in station coordinates.
 if(meta.key==="masuho")return [[43.3,-7.386,66.7,57.2,-3.,79.]];
 return (meta.interiors||[]).filter(([x,,z,X,,Z])=>
  X-x>3&&X-x<16&&Z-z>3&&Z-z<18
 ).slice(0,2);
}

function tableHeights(parts,room,heights,data,scale,tx,tz,pad,W,row,w,h){
 const [x,y,z,X,,Z]=room;
 const low=y+.365,high=y+1.28;
 const trays=[];
 function writeTop(p,a,b,c,ux,uz,vx,vz,det,overlay){
  const l=Math.max(pad,Math.floor(tx+scale*Math.min(p[a],p[b],p[c]))),
        r=Math.min(pad-1+w,Math.floor(tx+scale*Math.max(p[a],p[b],p[c]))),
        bot=Math.max(row+pad,Math.floor(tz+scale*Math.min(p[a+2],p[b+2],p[c+2]))),
        top=Math.min(row+h+pad-1,Math.floor(tz+scale*Math.max(p[a+2],p[b+2],p[c+2])));
  const h16=Math.round((p[a+1]+8)*2048);
  const du=vz/(det*scale),dv=-uz/(det*scale);
  for(let j=bot;j<=top;j++){
   const rx=(l+.5-tx)/scale-p[a],rz=(j+.5-tz)/scale-p[a+2];
   let u=(rx*vz-rz*vx)/det,v=(rz*ux-rx*uz)/det;
   for(let col=l;col<=r;col++,u+=du,v+=dv){
    if(u<-.0001||v<-.0001||u+v>1.0001)continue;
    const at=W*j+col;
    const rise=h16-heights[at];
    if(rise<=0)continue;
    if(overlay){
     // Alpha marks the accepted tray footprint. Other metal objects
     // can sit at the same height as wood or ceramic tableware.
     if(rise<9||rise>51||data[4*at+3])continue;
     data[4*at+3]=255;
    }
    heights[at]=h16;
   }
  }
 }
 // Reuse the renderer's conservative run bounds where they are available.
 // On the regular path a whole packet becomes a single run.
 for(const {glass,attrs,index,first,last,boxes,stride} of parts){
  if(glass)continue;
  const {position:p,normal:n,ink}=attrs;
  const step=boxes&&stride>0?stride:last-first;
  for(let start=first,q=0;start<last;start+=step,q+=6){
   if(boxes&&(boxes[q]>X||boxes[q+2]>Z||boxes[q+3]<x||boxes[q+5]<z||
      boxes[q+1]>high||boxes[q+4]<low))continue;
   const stop=Math.min(last,start+step);
   for(let k=start;k<stop;k+=3){
    const i=index[k],a=3*i;
    const kind=ink[4*i+3];
    if(!tops[kind]||n[a+1]<124)continue;
    const level=p[a+1];
    if(level<low||level>high)continue;
    const b=3*index[k+1],c=3*index[k+2];
    if(n[b+1]<124||n[c+1]<124||Math.abs(level-p[b+1])>.001||Math.abs(level-p[c+1])>.001)continue;
    const ux=p[b]-p[a],uz=p[b+2]-p[a+2],vx=p[c]-p[a],vz=p[c+2]-p[a+2],det=ux*vz-uz*vx;
    if(Math.abs(det)<.0052)continue;
    if(kind===metalTop){
     if(Math.abs(det)>.075)trays.push({p,a,b,c,ux,uz,vx,vz,det});
    }else writeTop(p,a,b,c,ux,uz,vx,vz,det,false);
   }
  }
 }
 // Maki's metal trays sit 14 mm above the wooden counter. Only accept
 // wide flat surfaces 4–25 mm above an existing support. Tall fixtures,
 // cabinet tops and narrow rails must not replace the table underneath.
 for(const {p,a,b,c,ux,uz,vx,vz,det} of trays)writeTop(p,a,b,c,ux,uz,vx,vz,det,true);
}
function objectBases(parts,room,heights,contacts,scale,tx,tz,W){
 const [x,y,z,X,,Z]=room,low=y+.365,high=y+1.38;
 // A high rim should not cast the same dark ring as the bottom of the cup.
 for(const {attrs:{position:p},begin,end} of parts){
  for(let k=begin;k<end;k+=3){
   const level=p[k+1];
   if(level<low||level>high)continue;
   const u=p[k],v=p[k+2];
   if(u<x||u>X||v<z||v>Z)continue;
   // The padded rectangle maps all in-range positions to positive pixels.
   const at=W*((tz+v*scale)|0)+((tx+u*scale)|0);
   const dh=(level+8)*2048-heights[at];
   if(dh<1.8||dh>=178)continue;
   const weight=Math.round(255*(1-dh/178)*Math.min(1,.5+.078*dh));
   if(weight>contacts[at])contacts[at]=weight;
  }
 }
}
function soften(heights,contacts,data,scale,W,H,fine){
 // RG holds support height in units of 1/2048 m. Bilinear filtering retains it
 // across a flat surface. Nearby ledges, food and the floor reject the mask.
 // Narrow the penumbra for the finer working tools and thin silk cords.
 const spread=fine?.68:1;
 // A tight occlusion core and a translucent outer wash. Fade the
 // kernel to its last texel so a row of cups cannot leave rings.
 const radius=Math.ceil(.046*scale*spread),n=(2*radius+1)**2;
 const offsets=new Int32Array(n),weights=new Uint16Array(n);
 let taps=0;
 for(let j=-radius;j<=radius;j++)for(let i=-radius;i<=radius;i++){
  const d=(i*i+j*j)/(scale*scale*spread*spread);
  if(d>=.0021)continue;
  const shape=.66*Math.exp(-d/.000305)+.34*Math.exp(-d/.001085);
  offsets[taps]=j*W+i;
  weights[taps++]=Math.round((fine?203:256)*shape*Math.min(1,(.0021-d)*1750));
 }
 for(let at=0;at<heights.length;at++){
  const h=heights[at];
  if(!h)continue;
  data[4*at]=h>>8;data[4*at+1]=h&255;
  const lo=heights[at-1],hi=heights[at+1],up=heights[at-W],down=heights[at+W];
  if(!lo||!hi||!up||!down)continue;
  // Continuous edge under a tray or paper overlaid on a work surface.
  const lift=Math.max(lo,hi,up,down)-h;
  const edge=lift>2&&lift<108?Math.min(163,48+3*lift):0;
  const weight=Math.max(contacts[at],edge);
  if(!weight)continue;
  for(let i=0;i<taps;i++){
   const s=at+offsets[i],p=4*s+2;
   const v=(weight*weights[i]+128)>>8;
   if(v>data[p]&&Math.abs(heights[s]-h)<=4)data[p]=v;
  }
 }
 return {data,W,H};
}

function tableMask(packet,areas,coords){
 const rooms=workAreas(packet.meta);
 if(!rooms.length)return;
 // Rigid batches share attribute storage. Recover the original draw spans
 // to skip whole streets that do not touch either shop, even with multi-draw.
 const parts=[],offsets=new Uint32Array(packet.packs.length);
 for(const ch of packet.chunks){
  const begin=offsets[ch.pack],end=begin+3*ch.n;
  offsets[ch.pack]=end;
  if(ch.group!=="solid"&&ch.group!=="glass")continue;
  parts.push({glass:ch.group==="glass",...packet.packs[ch.pack],bounds:ch.bounds,boxes:ch.boxes,stride:ch.stride,
              first:ch.start,last:ch.start+ch.count,begin,end});
 }
 const width=Math.max(...rooms.map(r=>r[3]-r[0]));
 const depth=rooms.reduce((s,r)=>s+r[5]-r[2],0);
 const scale=Math.min(98,Math.floor(1370/Math.max(width,depth)),Math.floor(Math.sqrt(739000/(width*depth))));
 if(scale<43)return;
 const pad=6,W=Math.ceil(width*scale)+2*pad,H=Math.ceil(depth*scale)+rooms.length*(2*pad+1);
 const heights=new Uint16Array(W*H),contacts=new Uint8Array(W*H);
 const data=new Uint8Array(W*H*4);

 let row=0;
 for(let q=0;q<rooms.length;q++){
  const [x,y,z,X,,Z]=rooms[q],w=Math.ceil((X-x)*scale),h=Math.ceil((Z-z)*scale);
  const nearby=parts.filter(({bounds:b})=>b[0]<=X&&b[2]<=Z&&b[3]>=x&&b[5]>=z&&
                                           b[1]<=y+1.38&&b[4]>=y+.365);
  const tx=pad-x*scale,tz=row+pad-z*scale;
  areas.set([x,z,X,Z],4*q);
  coords.set([scale/W,scale/H,tx/W,tz/H],4*q);
  tableHeights(nearby,rooms[q],heights,data,scale,tx,tz,pad,W,row,w,h);
  objectBases(nearby,rooms[q],heights,contacts,scale,tx,tz,W);
  row+=h+2*pad+1;
 }
 const fine=["akaneya","fushin","katani","koya","kurumi","yuzen"].includes(packet.meta.key);
 return soften(heights,contacts,data,scale,W,H,fine);
}

// Warm materials already reference these uniforms. Fill each scene's
// own arrays in place so no program inherits the previous shop's mask.
export function prepareSurfaces(packet,shared,textures,DataTexture,linear){
 bindLinen(packet);
 const areas=shared.tableAreas.value,coords=shared.tableCoords.value;
 const mask=tableMask(packet,areas,coords);
 let atlas=null;
 if(mask){
  atlas=new DataTexture(mask.data,mask.W,mask.H);
  atlas.magFilter=atlas.minFilter=linear;
  atlas.generateMipmaps=false;atlas.needsUpdate=true;
  textures.push(atlas);
 }else coords.fill(0);
 shared.tableContact.value=atlas;
}
