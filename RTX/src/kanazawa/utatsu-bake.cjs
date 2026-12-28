// node utatsu-bake.cjs <path-to-assets/kanazawa> [utatsu-fit.bin]
// No GPU or third-party codecs. The fallback is the source of truth.
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url"),{gzipSync}=require("node:zlib");

// Only herbs need reseating. Decode the same vertex order as makeGrove,
// including split blades, without loading textures or creating a renderer.
function planting(bytes){
 const len=new DataView(bytes).getUint32(0,true);
 const {step,groups}=JSON.parse(new TextDecoder().decode(new Uint8Array(bytes,4,len)));
 const herbs=[];
 let off=4+len;
 for(const [layer,n,indices] of groups){
  const T=n<65536?Uint16Array:Uint32Array;
  const at=(off+19*n+3)&~3;
  if(layer==="herb"){
   const p=new Float32Array(3*n),uv=new Float32Array(2*n),ink=new Uint8Array(4*n);
   const v=new Int16Array(bytes,off,n*3),tex=new DataView(bytes,off+9*n,4*n);
   const color=new Uint8Array(bytes,off+13*n,4*n),factor=1/65535;
   for(let i=0;i<n;i++){
    for(let j=0;j<3;j++)p[3*i+j]=v[n*j+i]/step;
    for(let j=0;j<2;j++)uv[2*i+j]=tex.getUint16(2*(n*j+i),true)*factor;
    for(let j=0;j<4;j++)ink[4*i+j]=color[n*j+i];
   }
   herbs.push({index:{array:new T(bytes,at,indices)},
    attributes:{position:{array:p,count:n},uv:{array:uv},ink:{array:ink}},
    computeBoundingSphere(){},boundingSphere:{radius:0}});
  }
  off=(at+indices*T.BYTES_PER_ELEMENT+3)&~3;
 }
 assert.equal(off,bytes.byteLength);
 return herbs;
}

// Same (C-B) x (A-B), Float32 accumulation and double normalisation
// as the campus BufferGeometry.computeVertexNormals, before draw sorting.
function normals({position:p,ix}){
 const n=new Float32Array(p.length);
 for(let i=0;i<ix.length;i+=3){
  const a=ix[i]*3,b=ix[i+1]*3,c=ix[i+2]*3;
  const u=p[c]-p[b],v=p[c+1]-p[b+1],w=p[c+2]-p[b+2];
  const r=p[a]-p[b],s=p[a+1]-p[b+1],t=p[a+2]-p[b+2];
  const x=v*t-w*s,y=w*r-u*t,z=u*s-v*r;
  for(let k=i;k<i+3;k++){
   const j=ix[k]*3;
   n[j]+=x;n[j+1]+=y;n[j+2]+=z;
  }
 }
 for(let i=0;i<n.length;i+=3){
  const x=n[i],y=n[i+1],z=n[i+2];
  const r=1/(Math.sqrt(x*x+y*y+z*z)||1);
  n[i]*=r;n[i+1]*=r;n[i+2]*=r;
 }
 return n;
}

// Derive the permutation from jobs.js itself. Replacing a draw sorter must
// never silently change culling bounds or affect the order inside a cell.
function assignCells(mesh,sorted){
 const {position:p,ix}=mesh,{ix:draw,runs:{offsets}}=sorted;
 const n=ix.length/3,head=new Int32Array(p.length/3).fill(-1),link=new Int32Array(n);
 const bucket=new Uint16Array(n).fill(65535);
 for(let i=n-1;i>=0;i--){const a=ix[3*i];link[i]=head[a];head[a]=i;}
 for(let k=0;k<offsets.length-1;k++){
  for(let j=offsets[k];j<offsets[k+1];j+=3){
   let i=head[draw[j]];
   while(i!==-1&&(bucket[i]!==65535||ix[3*i+1]!==draw[j+1]||ix[3*i+2]!==draw[j+2]))i=link[i];
   assert(i!==-1,"new draw triangle");bucket[i]=k;
  }
 }
 assert(!bucket.includes(65535));
 return bucket;
}

function cook(api,source,survey,herbs){
 const {fitHash,fitKey,fitVersion,summitCore,joinSummit,groundIndex,groundProbe,grassRuns,fitHerbs}=api;
 const key=fitKey(source,survey,herbs);
 const {cols,rim,size,core}=summitCore(source.meshes);
 const patch=joinSummit(source.meshes,survey,source.curb),{position:p,parkTone:q,ix}=patch;
 const {start,entries}=groundIndex(patch);
 const counts=[],shift=[];
 fitHerbs(herbs,groundProbe(patch,{start,entries}),(x,y,z)=>{
  const j=shift.length;
  if(j&&x===shift[j-3]&&y===shift[j-2]&&z===shift[j-1])counts[counts.length-1]++;
  else {counts.push(1);shift.push(x,y,z);}
 });
 const header=Uint32Array.of(0x31535455,fitVersion,key,0,p.length/3-size,ix.length-core.length,entries.length,counts.length);
 const parts=[Buffer.from(header.buffer)];
 function plane(a,stride=1,base=0,n=a.length,delta=false){
  const src=new Uint32Array(a.buffer,a.byteOffset,a.length);
  const bytes=Buffer.alloc(n*4);
  let prev=0;
  for(let i=0,j=base;i<n;i++,j+=stride){
   const value=src[j]-prev;
   if(delta)prev=src[j];
   bytes[i]=value;bytes[i+n]=value>>>8;bytes[i+n*2]=value>>>16;bytes[i+n*3]=value>>>24;
  }
  parts.push(bytes);
 }
 function floats(a,channels,first=0){
  for(let j=0;j<channels;j++)plane(a,channels,first*channels+j,a.length/channels-first);
 }
 function list(a,first=0){plane(a,1,first,a.length-first,true);}
 plane(p,3,1,cols*rim);plane(q,4,3,size);
 floats(p,3,size);floats(q,4,size);list(ix,core.length);
 floats(normals(patch),3);list(start);list(entries);
 plane(Uint32Array.from(counts));floats(Float32Array.from(shift),3);
 for(const m of [patch,...[20,21].map(id=>source.meshes.find(m=>m.id===id))]){
  const ordered=grassRuns(m.position,m.ix),{boxes,offsets,pad}=ordered.runs;
  assert.equal(pad,.10);assert(offsets.length<=65536);
  plane(Uint32Array.of(offsets.length-1));floats(boxes,6);list(offsets);
  const buckets=Buffer.from(assignCells(m,ordered).buffer);
  parts.push(buckets);
  if(buckets.length%4)parts.push(Buffer.alloc(4-buckets.length%4));
 }
 parts.push(Buffer.from(api.groundShade(source)));
 const raw=Buffer.concat(parts);
 raw.writeUInt32LE(fitHash(raw.subarray(16)),12);
 return raw;
}

async function main(){
 const root=path.resolve(process.argv[2]||".");
 const out=path.resolve(process.argv[3]||path.join(root,"utatsu-fit.bin"));
 const load=name=>import(pathToFileURL(path.join(root,name+".js")));
 const api={...await load("jobs"),...await load("utatsu-ground"),...await load("grove")};
 const read=(id,kind)=>api.processAsset({id,kind,batch:false,compressed:fs.readFileSync(path.join(root,id))});
 const [look,{summit},plants]=await Promise.all([read("lookout.bin","lookout"),read("terrain.bin","utatsu"),read("grove.bin","raw")]);
 const raw=cook(api,look,summit,planting(plants));
 const bytes=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength);
 const restored=api.openFit(bytes,look,summit,planting(plants),true);
 assert(restored,"fit decoder rejected new payload");
 for(const id of [0,20,21]){
  const m=id===0?restored.patch:look.meshes.find(t=>t.id===id);
  assert.deepEqual(restored.draws[id],api.grassRuns(m.position,m.ix));
 }
 const compressed=gzipSync(raw,{level:9});
 fs.writeFileSync(out,compressed);
 console.log(JSON.stringify({out,version:api.fitVersion,raw:raw.length,gzip:compressed.length,spans:restored.seats.counts.length}));
}
module.exports={normals,cook,planting};
if(require.main===module)main().catch(e=>{console.error(e);process.exitCode=1;});
