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
    source??=URL.createObjectURL(new Blob([compute.toString(),"\n(",install.toString(),")();"],{type:"text/javascript"}));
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
 const chunks=[];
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
 }else if(task.kind==="region"){
  for(const {type,p:n,f,lo,hi} of meta){
   const v=take(Uint16Array,n*3),position=new Float32Array(n*3);
   for(let k=0;k<3;k++){
    const step=(hi[k]-lo[k])/65535;
    for(let i=k;i<v.length;i+=3)position[i]=lo[k]+v[i]*step;
   }
   const attrs={position};
   if(type!==2)attrs.parkTone=take(Uint8Array,n*4);
   const ix=indices(f*3,n<65536);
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
 return {meta,chunks,packs};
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
