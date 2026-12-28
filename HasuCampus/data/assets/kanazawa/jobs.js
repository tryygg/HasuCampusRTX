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
function releaseSource(){
 if(!live&&source){URL.revokeObjectURL(source);source=null;}
}
function pump(){
 while(queue.length){
  const job=queue[0];
  if(job.signal?.aborted){queue.shift();job.resolve(null);continue;}
  if(disabled){
   queue.shift();job.runLocal();continue;
  }
  if(!idle.length&&live>=limit)return;
  let worker=idle.pop();
  if(!worker){
   try{
    source??=URL.createObjectURL(new Blob([grassRuns.toString(),"\n",fitDisplays.toString(),"\n",compute.toString(),"\n(",install.toString(),")();"],{type:"text/javascript"}));
    worker=new Worker(source,{name:"Hasu assets"});live++;
   }catch{disabled=true;continue;}
  }
  queue.shift();
  clearTimeout(worker.expiry);
  // An unclaimed hover must not occupy a worker and hundreds of MB while
  // the player travels elsewhere. Claimed previews leave the map before
  // being awaited, so trimming it cannot terminate a real visit.
  const detach=()=>{
   worker.onmessage=worker.onerror=worker.onmessageerror=null;
   job.signal?.removeEventListener("abort",cancel);
  };
  const cancel=()=>{
   detach();worker.terminate();live--;
   job.resolve(null);pump();
  };
  job.signal?.addEventListener("abort",cancel,{once:true});
  const release=()=>{
   detach();
   idle.push(worker);
   worker.expiry=setTimeout(()=>{
    const i=idle.indexOf(worker);
    if(i<0)return;
    idle.splice(i,1);live--;worker.terminate();
    releaseSource();
   },45000);
   pump();
  };
  worker.onmessage=({data})=>{
   release();
   if(data.error)job.runLocal();
   else job.resolve(data.output);
  };
  worker.onerror=worker.onmessageerror=e=>{
   e.preventDefault();detach();worker.terminate();live--;disabled=true;
   job.runLocal();pump();
  };
  try{worker.postMessage(job.data,job.transfer);}
  catch{detach();worker.terminate();live--;disabled=true;job.runLocal();}
 }
 releaseSource();
}
export function processAsset(data,transfer=[],retry=()=>data,signal){
 return new Promise((resolve,reject)=>{
  // Only a requested visit may fall back to decoding on the UI thread.
  const runLocal=()=>signal?resolve(null):Promise.resolve().then(retry).then(compute).then(resolve,reject);
  queue.push({data,transfer,runLocal,resolve,signal});pump();
 });
}
// A preview is consumed exactly once. Replanting, drawing and staging for
// D3D12 can mutate the decoded arrays. Never hand them to two live scenes.
const previews=new Map();
let hint="",expires=0;
export function trimPreviews(keep="",dropIdle=false){
 if(dropIdle){
  // An idle isolate may still own the previous inflate buffers. Real jobs
  // and previews already claimed by the loading screen are never interrupted.
  while(idle.length){
   const worker=idle.pop();
   clearTimeout(worker.expiry);worker.terminate();live--;
  }
  releaseSource();
 }
 if(keep&&keep===hint)return;
 clearTimeout(expires);
 for(const item of previews.values())item.control.abort();
 previews.clear();hint="";
}
export function previewAsset(place,url,kind,id,batch){
 if(disabled||globalThis.navigator?.connection?.saveData)return;
 trimPreviews(place);hint=place;
 if(previews.has(url))return previews.get(url).result;
 clearTimeout(expires);expires=setTimeout(trimPreviews,20000);
 const control=new AbortController();
 // Failed speculative requests must never break a later real visit.
 const result=loadAsset(url,kind,id,batch,control.signal).catch(()=>null);
 previews.set(url,{control,result,kind,batch,id});
 return result;
}
export async function readAsset(url,kind,id,batch){
 const item=previews.get(url);
 if(item&&item.kind===kind&&item.id===id&&!!item.batch===!!batch){
  previews.delete(url);
  const data=await item.result;
  if(data)return data;
 }
 return loadAsset(url,kind,id,batch);
}
async function loadAsset(url,kind,id,batch,signal){
 async function get(){
  async function bytes(path){
   const res=await fetch(path,signal?{signal,priority:"low"}:undefined);
   if(!res.ok)throw Error(id+" "+res.status);
   return res.arrayBuffer();
  }
  const tagged=kind==="walk"&&(id==="higashi"||id==="omicho");
  const [compressed,fittings]=await Promise.all([bytes(url),tagged?
    bytes(new URL(id+"-attachments.bin",url)).catch(()=>null):null]);
  return {kind,id,batch,compressed,fittings};
 }
 const task=await get();
 if(signal?.aborted)return null;
 return processAsset(task,[task.compressed],get,signal);
}

// A tiny index from bake_fittings.mjs identifies the original lanterns
// and price cards, including their lettering. Split only those faces into
// two small draws. The remaining street keeps its static batched shader.
function fitDisplays(plan,chunks,bounds){
 const keep=[],parts=new Map();
 for(const [n,ranges] of plan.parts){
  const old=chunks[n],ix=old.ix;
  if(old.group!=="solid"&&old.group!=="print")throw Error("Unexpected fixture material");
  let part=parts.get(old.group);
  if(!part){
   part={group:old.group,ix:[],attrs:{position:[],uv:[],normal:[],ink:[],detail:[],suspension:[]}};
   parts.set(old.group,part);
  }
  let start=0,take=0;
  const used=new Map();
  for(const [first,count,id] of ranges){
   const anchor=plan.pivots[id];
   if(first<start||first%3||count%3||count<=0||first+count>ix.length||anchor?.length!==4)
    throw Error("Invalid fixture range");
   for(let t=first;t<first+count;t++){
    const v=ix[t];let h=used.get(v);
    if(h===undefined){
     h=part.attrs.position.length/3;used.set(v,h);
     for(const name in old.attrs){
      const input=old.attrs[name],width=input.length/old.n;
      for(let k=0;k<width;k++)part.attrs[name].push(input[v*width+k]);
     }
     part.attrs.suspension.push(...anchor);
    }
    part.ix.push(h);
   }
   start=first+count;take+=count;
  }
  const index=new ix.constructor(ix.length-take);
  let at=0;start=0;
  for(const [first,count] of ranges){
   index.set(ix.subarray(start,first),at);at+=first-start;start=first+count;
  }
  index.set(ix.subarray(start),at);keep.push([old,index]);
 }
 const inserts=[];
 function append(group,attrs,index){
  const data={position:new Float32Array(attrs.position),normal:new Int8Array(attrs.normal),
   uv:new Float32Array(attrs.uv),ink:new Uint8Array(attrs.ink),detail:new Uint8Array(attrs.detail)};
  if(attrs.suspension)data.suspension=new Float32Array(attrs.suspension);
  inserts.push({group,n:data.position.length/3,ix:new Uint32Array(index),attrs:data,
    rigid:false,bounds:bounds(data.position)});
 }
 for(const part of parts.values())append(part.group,part.attrs,part.ix);
 if(plan.trays.length){
  // Two crossing low veils per seafood tray. They stay below the labels
  // and use the same translucent pass as the hot broth across the aisle.
  const fog={position:[],normal:[],uv:[],ink:[],detail:[]},index=[];
  for(const [i,[x,y,z,nx,nz]] of plan.trays.entries())for(const s of [-1,1]){
   const v=fog.position.length/3;
   for(const b of [0,1])for(const a of [-.5,.5]){
    const depth=.23*s*a+.06*s;
    fog.position.push(x+.55*a*nz+depth*nx,y-.017+.152*b-.19*depth,z-.55*a*nx+depth*nz);
    fog.normal.push(0,127,0);fog.uv.push(a+.5,b);
    fog.ink.push(206,233,248,121);fog.detail.push((i*83+47*s)&255,255);
   }
   index.push(v,v+1,v+2,v+2,v+1,v+3);
  }
  append("mist",fog,index);
 }
 // No mutation before every range has passed validation.
 for(const [part,ix] of keep)part.ix=ix;
 chunks.push(...inserts);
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
 const {compressed}=task;
 const stream=new Blob([compressed]).stream().pipeThrough(new DecompressionStream("gzip"));
 const trailer=ArrayBuffer.isView(compressed)
    ?new DataView(compressed.buffer,compressed.byteOffset+compressed.byteLength-8,8)
    :new DataView(compressed,compressed.byteLength-8,8);
 const lengthHint=trailer.getUint32(4,true);
 let bytes;
 if(lengthHint>=4*1024*1024&&lengthHint<=256*1024*1024){
  // Large single-member assets: stream straight into the final planar
  // buffer. Do not retain an extra joined Response while decoding vertices.
  const reader=stream.getReader(),output=new Uint8Array(lengthHint);
  let at=0;
  try{
   for(;;){
    const {done,value}=await reader.read();
    if(done)break;
    output.set(value,at);at+=value.length;
   }
  }finally{reader.releaseLock();}
  if(at!==lengthHint)throw Error("Incomplete decompression "+task.id);
  bytes=output.buffer;
 }else bytes=await new Response(stream).arrayBuffer();
 if(task.kind==="raw")return bytes;
 const length=new DataView(bytes).getUint32(0,true);
 const meta=JSON.parse(new TextDecoder().decode(new Uint8Array(bytes,4,length)));
 let offset=4+length;
 const chunks=[],summit=task.kind==="utatsu"?[]:null;
 const batches=new Map();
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
 if(task.kind==="grove"){
  // Grove sectors can contain odd vertex counts. The planar UV stream
  // following the byte normals is then not aligned to a ushort boundary.
  const groups=[];
  for(const [layer,n,count] of meta.groups){
   const v=take(Int16Array,3*n),ns=take(Int8Array,3*n);
   let st;
   if(offset&1){st=new Uint16Array(bytes.slice(offset,offset+4*n));offset+=4*n;}
   else st=take(Uint16Array,2*n);
   const col=take(Uint8Array,4*n),bend=take(Uint8Array,2*n);
   const position=new Float32Array(n*3),normal=new Int8Array(n*3);
   const uv=new Float32Array(n*2),ink=new Uint8Array(n*4),growth=new Uint8Array(n*2);
   const scale=1/(layer==="branches"?8192:65535),step=meta.step;
   for(let i=0,j=0,k=0,h=0;i<n;i++,j+=3,k+=2,h+=4){
    position[j]=v[i]/step;position[j+1]=v[n+i]/step;position[j+2]=v[2*n+i]/step;
    normal[j]=ns[i];normal[j+1]=ns[n+i];normal[j+2]=ns[2*n+i];
    uv[k]=st[i]*scale;uv[k+1]=st[n+i]*scale;
    ink[h]=col[i];ink[h+1]=col[n+i];ink[h+2]=col[2*n+i];ink[h+3]=col[3*n+i];
    growth[k]=bend[i];growth[k+1]=bend[n+i];
   }
   // Herb bounds are computed after the roots have been reseated.
   groups.push({layer,position,normal,uv,ink,growth,ix:indices(count,n<65536).slice(),
    box:layer==="herb"?null:bounds(position)});
  }
  if(offset!==bytes.byteLength)throw Error("Incomplete planting data");
  bytes.transfer?.(0);
  return {groups,wood:meta.wood};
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
  bytes.transfer?.(0);
  return {curb:meta.curb,meshes};
 }
 if(task.kind==="walk"){
  if(meta.key!==task.id)throw Error("Invalid walk "+task.id);
  // One lookup table per worker, shared by successive destinations.
  if(!compute.half){
   const half=compute.half=new Float32Array(65536);
   for(let i=0;i<65536;i++){
    const e=(i>>10)&31,m=i&1023;
    half[i]=(i>>15?-1:1)*(e?Math.pow(2,e-15)*(1+m/1024):m/16777216);
   }
  }
  const half=compute.half;
  // First visit the planar views, including the original paint-kind plane.
  // This gives the exact vertex count per draw group before allocating it.
  const spans=[];
  for(const [group,n,count,lo,hi,seams=0] of meta.chunks){
   const pos=take(Uint16Array,3*n),tex=take(Uint16Array,2*n),ns=take(Int8Array,3*n);
   const rgba=take(Uint8Array,4*n),mask=take(Uint8Array,2*n);
   const ix=indices(count,n<=65535);
   if(seams<0||seams>n||offset+seams*16>bytes.byteLength)throw Error("Invalid seam table "+task.id);
   const ids=seams?take(Uint32Array,seams):null,p=seams?take(Float32Array,seams*3):null;
   // Shader-driven fish, rides and clockwork must retain their own ranges.
   let rigid=!["water","glass","mist","tedoriMotion","glow","print","cloth","winter"].includes(group);
   for(let j=n*3;rigid&&j<n*4;j++)if(rgba[j]>=95||rgba[j]===65)rigid=false;
   if(task.batch&&rigid)batches.set(group,(batches.get(group)||0)+n);
   spans.push({group,n,lo,hi,seams,pos,tex,ns,rgba,mask,ix,ids,p,rigid});
  }
  const allocate=n=>({position:new Float32Array(3*n),uv:new Float32Array(2*n),
   normal:new Int8Array(3*n),ink:new Uint8Array(4*n),detail:new Uint8Array(2*n)});
  for(const [group,n] of batches)batches.set(group,{attrs:allocate(n),offset:0});
  for(const {group,n,lo,hi,seams,pos,tex,ns,rgba,mask,ix,ids,p,rigid} of spans){
   // Decode into the final shared buffer, with per-chunk views for bounds,
   // hangers and decals. No full second copy of the market's 4.57M vertices.
   const batch=rigid&&batches.get(group);
   let attrs;
   if(batch){
    const a=batch.attrs,from=batch.offset,to=batch.offset+=n;
    attrs={position:a.position.subarray(from*3,to*3),uv:a.uv.subarray(from*2,to*2),
     normal:a.normal.subarray(from*3,to*3),ink:a.ink.subarray(from*4,to*4),detail:a.detail.subarray(from*2,to*2)};
   }else attrs=allocate(n);
   const {position,uv,normal,ink,detail}=attrs;
   const dx=hi[0]-lo[0],dy=hi[1]-lo[1],dz=hi[2]-lo[2];
   for(let j=0,i=0;j<n;j++,i+=3){
    position[i]=lo[0]+pos[j]*dx/65535;
    position[i+1]=lo[1]+pos[n+j]*dy/65535;
    position[i+2]=lo[2]+pos[2*n+j]*dz/65535;
    normal[i]=ns[j];normal[i+1]=ns[n+j];normal[i+2]=ns[2*n+j];
   }
   if(group==="print"){
    for(let j=0,i=0;j<n;j++,i+=2){uv[i]=tex[j]/65535;uv[i+1]=tex[n+j]/65535;}
   }else{
    for(let j=0,i=0;j<n;j++,i+=2){uv[i]=half[tex[j]];uv[i+1]=half[tex[n+j]];}
   }
   for(let j=0,i=0,h=0;j<n;j++,i+=4,h+=2){
    ink[i]=rgba[j];ink[i+1]=rgba[n+j];ink[i+2]=rgba[2*n+j];ink[i+3]=rgba[3*n+j];
    detail[h]=mask[j];detail[h+1]=mask[n+j];
   }
   if(seams){
    for(let j=0;j<seams;j++){
     const v=ids[j];
     if(v>=n)throw Error("Invalid seam index "+task.id);
     position[3*v]=p[j];position[3*v+1]=p[seams+j];position[3*v+2]=p[2*seams+j];
    }
   }
   chunks.push({group,n,ix,attrs,bounds:bounds(position),rigid});
  }
  if(task.fittings){
   try{
    const data=new Blob([task.fittings]).stream().pipeThrough(new DecompressionStream("gzip"));
    const plan=await new Response(data).json();
    const checksum=trailer.getUint32(0,true);
    if(plan.version===1&&plan.source===checksum&&plan.id===task.id)fitDisplays(plan,chunks,bounds);
   }catch{/* Missing or mismatched authoring data leaves the static mesh intact. */}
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
  // The market's glass, hot steam and low ice veils have identical
  // vertex formats. Share storage only. Each item keeps its own depth
  // sort key, bounds and renderOrder, including when multi-draw is off.
  const pane=task.batch&&task.id==="omicho"&&(chunk.group==="glass"||chunk.group==="mist");
  const group=pane?"glazing":chunk.group;
  const merge=task.batch&&(chunk.rigid||pane);
  let pack=merge?byGroup.get(group):null;
  if(!pack){
   pack={parts:[],vertices:0,indices:0,pane};
   if(merge)byGroup.set(group,pack);
   packs.push(pack);
  }
  chunk.pack=packs.indexOf(pack);chunk.start=pack.indices;chunk.count=chunk.ix.length;
  pack.parts.push(chunk);pack.vertices+=chunk.n;pack.indices+=chunk.count;
 }
 for(const pack of packs){
  const parts=pack.parts,first=parts[0],base=first.attrs;
  const batching=task.batch&&(first.rigid||pack.pane);
  const single=parts.length===1;
  const batch=batching&&batches.get(first.group);
  pack.attrs=batch?batch.attrs:{};
  if(!batch)for(const k of Object.keys(base)){
   const a=base[k],length=pack.vertices*(a.length/first.n);
   pack.attrs[k]=single?(a.buffer===bytes?a.slice():a):new a.constructor(length);
  }
  pack.index=single?first.ix.slice():new Uint32Array(pack.indices);
  let v=0;
  for(const chunk of parts){
   if(!single){
    if(!batch)for(const k of Object.keys(base))pack.attrs[k].set(chunk.attrs[k],v*(base[k].length/first.n));
    for(let i=0;i<chunk.count;i++)pack.index[chunk.start+i]=chunk.ix[i]+v;
   }
   if(batching){
    // Fixed runs of adjacent triangles keep painter order even on exact
    // depth ties. A conservative per-run box skips invisible subranges.
    // One range per ice tray. Its fragment shader fades completely
    // beyond eight metres. Keep the original indices and winding.
    const cold=pack.pane&&chunk.group==="mist"&&chunk.attrs.ink[3]===121;
    const stride=cold?12:3*512,length=Math.ceil(chunk.count/stride);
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
  delete pack.parts;delete pack.pane;
 }
 const result={meta,chunks,packs};
 if(summit)result.summit=new Float32Array(summit);
 // All returned views own their buffers. Retire the decompressed source
 // now so a sleeping worker never keeps a complete second district alive.
 bytes.transfer?.(0);
 return result;
}

// Reconstruct the same per-object bounds and attribute types. Only buffer
// storage is shared. The stock WebGL path also understands drawRange.
// Each packet belongs to one visit. Renderer caches may retain its attributes
// until a later draw, even after their GPU objects were deleted. Only retire
// storage known to come from this packet, never shared canopy textures.
function packetDisposer(packs){
 const buffers=new Set();
 // Ignore small views up front. Unbatched scenes can own thousands of
 // short attributes, which should be reclaimed normally by the VM.
 function remember(buffer){
  if(buffer.byteLength>=65536&&buffer.transfer)buffers.add(buffer);
 }
 for(const {index,attrs} of packs){
  remember(index.buffer);
  for(const array of Object.values(attrs))remember(array.buffer);
 }
 return ()=>{
  for(const buffer of buffers)if(buffer.byteLength)buffer.transfer(0);
  buffers.clear();
 };
}
export function installMeshes(packet,Geometry,Attribute,visit){
 const buffers=packet.packs.map(({index,attrs})=>{
  const values={};
  for(const [name,a] of Object.entries(attrs)){
   const width=name==="uv"||name==="detail"?2:name==="ink"||name==="parkTone"||name==="suspension"?4:3;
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
   const glazing=c.group==="glass"||c.group==="mist";
   g.userData.runs={boxes:c.boxes,stride:c.stride,glazing,pad:glazing?.18:typeof c.group==="number"?.05:2};
  }
  visit(g,c.group);
 }
 return packetDisposer(packet.packs);
}
