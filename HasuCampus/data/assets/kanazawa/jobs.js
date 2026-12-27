// Pure data jobs, shared by the walks and the native renderer. No WebGL,
// DOM or scene graph crosses the worker boundary. A failed worker can
// always retry with the original source on the current thread.
const idle=[],queue=[];
const limit=Math.max(1,Math.min(4,(globalThis.navigator?.hardwareConcurrency||4)-2));
let live=0,disabled=typeof Worker==="undefined",source;
function install(){
 self.onmessage=async({data})=>{
  try{
   const output=await compute(data),transfer=new Set();
   function collect(v){
    if(!v||typeof v!=="object")return;
    if(ArrayBuffer.isView(v))transfer.add(v.buffer);
    else if(v instanceof ArrayBuffer)transfer.add(v);
    else for(const k of Object.keys(v))collect(v[k]);
   }
   collect(output);
   self.postMessage({output},Array.from(transfer));
  }catch(e){self.postMessage({error:String(e.stack||e)});}
 };
}
function pump(){
 while(queue.length){
  const job=queue[0];
  if(disabled){
   queue.shift();job.runLocal();continue;
  }
  if(!idle.length&&live>=limit)return;
  let worker=idle.pop();
  if(!worker){
   try{
    source??=URL.createObjectURL(new Blob([grassRuns.toString(),"\n",compute.toString(),"\n(",install.toString(),")();"],{type:"text/javascript"}));
    worker=new Worker(source,{name:"Hasu assets"});live++;
   }catch{disabled=true;continue;}
  }
  queue.shift();
  clearTimeout(worker.expiry);
  const release=()=>{
   worker.onmessage=worker.onerror=worker.onmessageerror=null;
   idle.push(worker);
   worker.expiry=setTimeout(()=>{
    const i=idle.indexOf(worker);
    if(i<0)return;
    idle.splice(i,1);live--;worker.terminate();
    if(!live&&source){URL.revokeObjectURL(source);source=null;}
   },45000);
   pump();
  };
  worker.onmessage=({data})=>{
   release();
   if(data.error)job.runLocal();
   else job.resolve(data.output);
  };
  worker.onerror=worker.onmessageerror=e=>{
   e.preventDefault();worker.terminate();live--;disabled=true;
   job.runLocal();pump();
  };
  try{worker.postMessage(job.data,job.transfer);}
  catch{worker.terminate();live--;disabled=true;job.runLocal();}
 }
}
export function processAsset(data,transfer=[],retry=()=>data){
 return new Promise((resolve,reject)=>{
  const runLocal=()=>Promise.resolve().then(retry).then(compute).then(resolve,reject);
  queue.push({data,transfer,runLocal,resolve});pump();
 });
}
export async function readAsset(url,kind,id,batch){
 async function get(){
  const res=await fetch(url);
  if(!res.ok)throw Error(id+" "+res.status);
  return {kind,id,batch,compressed:await res.arrayBuffer()};
 }
 const task=await get();
 return processAsset(task,[task.compressed],get);
}

// The opaque lawn and its wind-bent grass. A cell owns whole triangles,
// including every tip reaching into the neighbouring cell. The 10 cm pad
// covers the storm preset. No LOD or cutoff.
export function grassRuns(p,src,cell=2){
 if(!(cell>0&&Number.isFinite(cell))||src.length%3)throw Error("Invalid verge grid");
 let x0=Infinity,z0=Infinity,x1=-Infinity,z1=-Infinity;
 for(let i=0;i<p.length;i+=3){
  x0=Math.min(x0,p[i]);x1=Math.max(x1,p[i]);
  z0=Math.min(z0,p[i+2]);z1=Math.max(z1,p[i+2]);
 }
 const nz=Math.floor((z1-z0)/cell)+1,n=(Math.floor((x1-x0)/cell)+1)*nz;
 if(!Number.isSafeInteger(n)||n<1||n>65535)throw Error("Invalid verge extent");
 const bucket=new Uint16Array(src.length/3),head=new Uint32Array(n);
 const bb=new Float32Array(n*6);
 for(let i=0;i<n;i++)bb.set([Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity],6*i);
 for(let i=0,t=0;i<src.length;i+=3,t++){
  const a=3*src[i],b=3*src[i+1],c=3*src[i+2];
  const x=(p[a]+p[b]+p[c])/3,z=(p[a+2]+p[b+2]+p[c+2])/3;
  const key=Math.floor((x-x0)/cell)*nz+Math.floor((z-z0)/cell);
  bucket[t]=key;head[key]+=3;
  for(let j=0;j<3;j++){
   const h=6*key+j;
   bb[h]=Math.min(bb[h],p[a+j],p[b+j],p[c+j]);
   bb[h+3]=Math.max(bb[h+3],p[a+j],p[b+j],p[c+j]);
  }
 }
 const count=head.reduce((sum,v)=>sum+(v>0),0);
 const boxes=new Float32Array(count*6),offsets=new Uint32Array(count+1);
 for(let i=0,j=0,at=0;i<n;i++){
  const size=head[i];
  if(!size)continue;
  boxes.set(bb.subarray(i*6,i*6+6),j*6);
  head[i]=at;offsets[j++]=at;at+=size;
 }
 offsets[count]=src.length;
 const ix=new src.constructor(src.length);
 for(let i=0,t=0;i<src.length;i+=3,t++){
  const key=bucket[t],j=head[key];head[key]+=3;
  ix[j]=src[i];ix[j+1]=src[i+1];ix[j+2]=src[i+2];
 }
 return {ix,runs:{boxes,offsets,pad:.10}};
}

async function compute(task){
 // Preserve the original floating-point box filter, including alpha
 // coverage fitted with twelve bisections. Only intermediate JS arrays go.
 if(task.kind==="mips"){
  let {width:w,height:h}=task,src=new Float32Array(task.pixels),levels=[];
  function coverage(threshold){
   let hit=0;
   for(let i=3;i<src.length;i+=4)hit+=src[i]>=threshold;
   return hit/(src.length/4);
  }
  const target=coverage(102);
  for(;;){
   const dst=new Uint8ClampedArray(src);
   if(levels.length){
    let lo=.5,hi=8;
    for(let i=0;i<12;i++){
     const mid=(lo+hi)/2;
     if(coverage(102/mid)<target)lo=mid;else hi=mid;
    }
    for(let j=3;j<dst.length;j+=4)dst[j]=src[j]*lo;
   }
   levels.push({data:new Uint8Array(dst.buffer),width:w,height:h});
   if(w<=8||h<=4)return levels;
   const next=new Float32Array(w*h);
   for(let y=0,t=0;y<h;y+=2)for(let x=0;x<w;x+=2,t+=4){
    const a=(y*w+x)*4,b=a+4,c=a+4*w,d=c+4;
    const u=src[a+3],v=src[b+3],s=src[c+3],r=src[d+3],weight=u+v+s+r;
    for(let k=0;k<3;k++)next[t+k]=weight>0?
     (src[a+k]*u+src[b+k]*v+src[c+k]*s+src[d+k]*r)/weight:
     (src[a+k]+src[b+k]+src[c+k]+src[d+k])/4;
    next[t+3]=weight/4;
   }
   w/=2;h/=2;src=next;
  }
 }
 const stream=new Blob([task.compressed]).stream().pipeThrough(new DecompressionStream("gzip"));
 const bytes=await new Response(stream).arrayBuffer();
 if(task.kind==="raw")return bytes;
 const length=new DataView(bytes).getUint32(0,true);
 const meta=JSON.parse(new TextDecoder().decode(new Uint8Array(bytes,4,length)));
 let offset=4+length;
 const chunks=[],summit=task.kind==="utatsu"?[]:null;
 function bounds(p){
  let x=Infinity,y=x,z=x,X=-x,Y=-x,Z=-x;
  for(let i=0;i<p.length;i+=3){
   x=Math.min(x,p[i]);X=Math.max(X,p[i]);
   y=Math.min(y,p[i+1]);Y=Math.max(Y,p[i+1]);
   z=Math.min(z,p[i+2]);Z=Math.max(Z,p[i+2]);
  }
  const a=(x+X)*.5,b=(y+Y)*.5,c=(z+Z)*.5;
  let r=0;
  for(let i=0;i<p.length;i+=3){
   const u=p[i]-a,v=p[i+1]-b,w=p[i+2]-c;
   r=Math.max(r,u*u+v*v+w*w);
  }
  return [x,y,z,X,Y,Z,Math.sqrt(r)];
 }
 function take(T,n){
  const v=new T(bytes,offset,n);offset+=v.byteLength;return v;
 }
 function indices(count,small){
  offset=(offset+3)&~3;
  const ix=take(small?Uint16Array:Uint32Array,count);
  offset=(offset+3)&~3;
  return ix;
 }
 if(task.kind==="lookout"){
  // Decode the Blender lookout in the same background job as decompression.
  const meshes=[];
  for(const {id,name,vertices:n,triangles,lo,hi} of meta.meshes){
   const v=take(Uint16Array,n*3),ns=take(Int8Array,n*3),rgb=take(Uint8Array,n*3);
   const original=take(n<=65535?Uint16Array:Uint32Array,triangles*3);
   offset=(offset+3)&~3;
   const position=new Float32Array(n*3),normal=new Float32Array(n*3),parkTone=new Float32Array(n*4);
   const delta=lo.map((x,k)=>(hi[k]-x)/65535);
   const fall=id===32?3.1:id===31?1.35:id===30?.65:0;
   for(let i=0,j=0,t=0;i<n;i++,j+=3,t+=4){
    position[j]=lo[0]+v[j]*delta[0]+(id===30?8.75:0);
    position[j+1]=lo[1]+v[j+1]*delta[1]-fall+(id===30?1.43:0);
    position[j+2]=lo[2]+v[j+2]*delta[2]+(id===30?5.15:0);
    normal[j]=ns[j]/127;normal[j+1]=ns[j+1]/127;normal[j+2]=ns[j+2]/127;
    parkTone[t]=rgb[j]/210;parkTone[t+1]=rgb[j+1]/210;parkTone[t+2]=rgb[j+2]/210;parkTone[t+3]=id;
   }
   const ranges=task.batch&&(id===20||id===21)?grassRuns(position,original):{ix:original.slice()};
   meshes.push({id,name,position,normal,parkTone,...ranges});
  }
  if(offset!==bytes.byteLength)throw Error("Invalid Utatsu mesh size");
  return {curb:meta.curb,meshes};
 }
 if(task.kind==="walk"){
  if(meta.key!==task.id)throw Error("Invalid walk "+task.id);
  const half=new Float32Array(65536);
  for(let i=0;i<65536;i++){
   const e=(i>>10)&31,m=i&1023;
   half[i]=(i>>15?-1:1)*(e?Math.pow(2,e-15)*(1+m/1024):m/16777216);
  }
  for(const [group,n,count,lo,hi,seams=0] of meta.chunks){
   function unpack(T,U,width,read){
    const input=take(T,n*width),o=new U(n*width);
    for(let k=0;k<width;k++)for(let j=0;j<n;j++){
     const v=input[n*k+j];o[j*width+k]=read?read(v,k):v;
    }
    return o;
   }
   const position=unpack(Uint16Array,Float32Array,3,(v,k)=>lo[k]+v*(hi[k]-lo[k])/65535);
   const uv=unpack(Uint16Array,Float32Array,2,group==="print"?v=>v/65535:v=>half[v]);
   const normal=unpack(Int8Array,Int8Array,3);
   const ink=unpack(Uint8Array,Uint8Array,4),detail=unpack(Uint8Array,Uint8Array,2);
   const ix=indices(count,n<=65535);
   if(seams){
    if(seams<0||seams>n||offset+seams*16>bytes.byteLength)throw Error("Invalid seam table "+task.id);
    const ids=take(Uint32Array,seams),p=take(Float32Array,seams*3);
    for(let j=0;j<seams;j++){
     const v=ids[j];
     if(v>=n)throw Error("Invalid seam index "+task.id);
     position[3*v]=p[j];position[3*v+1]=p[seams+j];position[3*v+2]=p[2*seams+j];
    }
   }
   // Some groups contain skinned-looking fish, clockwork or carnival
   // rides driven entirely by their vertex shader. Leave those ranges whole.
   let rigid=!["water","glass","mist","tedoriMotion","glow","print","cloth","winter"].includes(group);
   for(let i=3;rigid&&i<ink.length;i+=4)if(ink[i]>=95||ink[i]===65)rigid=false;
   chunks.push({group,n,ix,attrs:{position,uv,normal,ink,detail},bounds:bounds(position),rigid});
  }
 }else if(task.kind==="region"||summit){
  // The GSI tiles share X and Z samples, but use independent 16-bit Y
  // ranges. Reuse the first decoded elevation on every common edge.
  const borders=summit&&new Map();
  for(const {type,p:n,f,lo,hi} of meta){
   const v=take(Uint16Array,n*3),position=new Float32Array(n*3);
   for(let k=0;k<3;k++){
    const step=(hi[k]-lo[k])/65535;
    for(let i=k;i<v.length;i+=3)position[i]=lo[k]+v[i]*step;
   }
   const attrs={position};
   if(type!==2)attrs.parkTone=take(Uint8Array,n*4);
   let ix=indices(f*3,n<65536);
   if(summit&&type===2){
    const cols=ix[1];
    if(ix[0]!==0||ix[2]!==1||cols<2||n%cols)throw Error("Invalid Utatsu elevation grid");
    function weld(i){
     const j=3*i,key=position[j]+","+position[j+2],y=borders.get(key);
     if(y===undefined)borders.set(key,position[j+1]);
     else position[j+1]=y;
    }
    for(let x=0;x<cols;x++){weld(x);weld(n-cols+x);}
    for(let r=cols;r<n-cols;r+=cols){weld(r);weld(r+cols-1);}
    // Remove exactly the cells replaced by the stitched lookout. Do this
    // before batching, so the raster and DXR paths get identical faces.
    if(lo[0]<18&&hi[0]>-19&&lo[2]<18&&hi[2]>-10.2){
     const inside=new Uint8Array(n);
     for(let i=0;i<n;i++){
      const j=i*3,x=position[j],z=position[j+2];
      if(x>-19&&x<18&&z>-10.2&&z<18){
       inside[i]=1;summit.push(x,position[j+1],z);
      }
     }
     let count=0;
     for(let j=0;j<ix.length;j+=3){
      const a=ix[j],b=ix[j+1],c=ix[j+2];
      if(inside[a]&&inside[b]&&inside[c])continue;
      ix[count++]=a;ix[count++]=b;ix[count++]=c;
     }
     ix=ix.subarray(0,count);
    }
   }
   // Woodland gets a new index buffer after replanting.
   chunks.push({group:type,n,ix,attrs,bounds:bounds(position),rigid:type!==3});
  }
 }else throw Error("Unknown asset job");
 if(offset!==bytes.byteLength)throw Error("Incomplete mesh "+task.id);
 // Share attribute buffers, not mesh identity. Draw order, object-level
 // visibility, original bounds and ray-tracing triangle order stay intact.
 const packs=[],byGroup=new Map();
 for(const chunk of chunks){
  const group=chunk.group;
  let pack=task.batch&&chunk.rigid?byGroup.get(group):null;
  if(!pack){
   pack={parts:[],vertices:0,indices:0};
   if(task.batch&&chunk.rigid)byGroup.set(group,pack);
   packs.push(pack);
  }
  chunk.pack=packs.indexOf(pack);chunk.start=pack.indices;chunk.count=chunk.ix.length;
  pack.parts.push(chunk);pack.vertices+=chunk.n;pack.indices+=chunk.count;
 }
 for(const pack of packs){
  const parts=pack.parts,first=parts[0],base=first.attrs;
  const batching=task.batch&&first.rigid;
  const single=parts.length===1;
  pack.attrs={};
  for(const k of Object.keys(base)){
   const a=base[k],length=pack.vertices*(a.length/first.n);
   pack.attrs[k]=single?(a.buffer===bytes?a.slice():a):new a.constructor(length);
  }
  pack.index=single?first.ix.slice():new Uint32Array(pack.indices);
  let v=0;
  for(const chunk of parts){
   if(!single){
    for(const k of Object.keys(base))pack.attrs[k].set(chunk.attrs[k],v*(base[k].length/first.n));
    for(let i=0;i<chunk.count;i++)pack.index[chunk.start+i]=chunk.ix[i]+v;
   }
   if(batching){
    // Fixed runs of adjacent triangles keep painter order even on exact
    // depth ties. A conservative per-run box skips invisible subranges.
    const stride=3*512,length=Math.ceil(chunk.count/stride);
    const boxes=new Float32Array(length*6),p=chunk.attrs.position,ix=chunk.ix;
    for(let i=0,b=0;i<chunk.count;i+=stride,b+=6){
     let x=Infinity,y=x,z=x,X=-x,Y=-x,Z=-x;
     const end=Math.min(chunk.count,i+stride);
     for(let t=i;t<end;t++){
      const j=3*ix[t];
      x=Math.min(x,p[j]);X=Math.max(X,p[j]);
      y=Math.min(y,p[j+1]);Y=Math.max(Y,p[j+1]);
      z=Math.min(z,p[j+2]);Z=Math.max(Z,p[j+2]);
     }
     boxes.set([x,y,z,X,Y,Z],b);
    }
    chunk.boxes=boxes;chunk.stride=stride;
   }
   v+=chunk.n;
   delete chunk.ix;delete chunk.attrs;
  }
  delete pack.parts;
 }
 const result={meta,chunks,packs};
 if(summit)result.summit=new Float32Array(summit);
 return result;
}

// Reconstruct the same per-object bounds and attribute types. Only buffer
// storage is shared. The stock WebGL path also understands drawRange.
export function installMeshes(packet,Geometry,Attribute,visit){
 const buffers=packet.packs.map(({index,attrs})=>{
  const values={};
  for(const [name,a] of Object.entries(attrs)){
   const width=name==="uv"||name==="detail"?2:name==="ink"||name==="parkTone"?4:3;
   values[name]=new Attribute(a,width,!(a instanceof Float32Array));
  }
  return {values,index:new Attribute(index,1)};
 });
 for(const c of packet.chunks){
  const g=new Geometry(),buf=buffers[c.pack];
  // Allocate Three's own bounds types before attaching the shared attributes.
  g.computeBoundingBox();g.computeBoundingSphere();
  const box=g.boundingBox;
  box.min.fromArray(c.bounds);box.max.fromArray(c.bounds,3);
  box.getCenter(g.boundingSphere.center);g.boundingSphere.radius=c.bounds[6];
  for(const [name,a] of Object.entries(buf.values))g.setAttribute(name,a);
  g.setIndex(buf.index);
  if(c.boxes){
   g.setDrawRange(c.start,c.count);
   g.userData.runs={boxes:c.boxes,stride:c.stride,pad:typeof c.group==="number"?.05:2};
  }
  visit(g,c.group);
 }
}
