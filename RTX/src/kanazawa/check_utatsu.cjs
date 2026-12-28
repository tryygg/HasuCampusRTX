// node check_utatsu.cjs <path-to-assets/kanazawa> [utatsu-fit.bin]. Exercises
// the shipped decompressor and terrain code, including unbatched WebGL.
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path");
const {pathToFileURL}=require("node:url");
const {cook,normals,planting}=require("./utatsu-bake.cjs");

// Read the stored plant groups independently so a sector boundary cannot
// hide a split blade. Keep the authored triangle shapes and root UVs.
function checkPlants(bytes,fitHerbs,sample,seatHerbs,seats,packet){
 const len=new DataView(bytes).getUint32(0,true);
 const {step,groups}=JSON.parse(new TextDecoder().decode(new Uint8Array(bytes,4,len)));
 let off=4+len,roots=0;
 const herbs=[];
 assert.equal(packet.groups.length,groups.length);
 for(const [j,[layer,n,indices]] of groups.entries()){
  const T=n<65536?Uint16Array:Uint32Array;
  const at=(off+19*n+3)&~3;
  const plant=packet.groups[j];
  assert.equal(plant.layer,layer);
  assert.deepEqual(plant.ix,new T(bytes,at,indices));
  const views=new DataView(bytes,off),scale=1/(layer==="branches"?8192:65535);
  for(let i=0;i<n;i++){
   for(let a=0;a<3;a++){
    const src=a*n+i;
    if(plant.position[3*i+a]!==Math.fround(views.getInt16(2*src,true)/step)||
       plant.normal[3*i+a]!==views.getInt8(6*n+src))throw Error("Grove pose "+j+" "+i);
   }
   for(let a=0;a<2;a++){
    const src=a*n+i;
    if(plant.uv[2*i+a]!==Math.fround(views.getUint16(9*n+2*src,true)*scale)||
       plant.growth[2*i+a]!==views.getUint8(17*n+src))throw Error("Grove UV "+j+" "+i);
   }
   for(let a=0;a<4;a++)if(plant.ink[4*i+a]!==views.getUint8(13*n+n*a+i))throw Error("Grove pigment "+j+" "+i);
  }
  if(layer==="herb"){
   const p=new Float32Array(3*n),uv=new Float32Array(2*n),ink=new Uint8Array(4*n);
   const v=new Int16Array(bytes,off,n*3),tex=new DataView(bytes,off+9*n,4*n);
   const color=new Uint8Array(bytes,off+13*n,4*n);
   for(let i=0;i<n;i++){
    for(let j=0;j<3;j++)p[3*i+j]=v[n*j+i]/step;
    for(let j=0;j<2;j++)uv[2*i+j]=tex.getUint16(2*(n*j+i),true)/65535;
    ink[4*i+3]=color[3*n+i];
   }
   herbs.push({original:p.slice(),index:{array:new T(bytes,at,indices)},
    attributes:{position:{array:p,count:n},uv:{array:uv},ink:{array:ink}},
    computeBoundingSphere(){},boundingSphere:{radius:0}});
  }
  off=(at+indices*T.BYTES_PER_ELEMENT+3)&~3;
 }
 assert.equal(off,bytes.byteLength);
 const cached=planting(bytes);
 seatHerbs(cached,seats);
 fitHerbs(herbs,sample);
 for(let i=0;i<herbs.length;i++){
  assert.deepEqual(cached[i].attributes.position.array,herbs[i].attributes.position.array,"seating changed");
  assert.deepEqual(cached[i].boundingSphere,herbs[i].boundingSphere);
 }
 for(const {attributes:{position,uv},original,index:{array:ix}} of herbs){
  const p=position.array;
  for(let i=0;i<position.count;i++){
   if(uv.array[i*2+1]!==0)continue;
   const x=p[3*i],y=p[3*i+1],z=p[3*i+2],h=sample(x,z);
   assert(h!==null&&y<=h&&y>h-.06,"unseated grass root");
   assert(sample(x,z,true)<=0,"grass on the path");
   roots++;
  }
  const shift=k=>p[k]-original[k];
  for(let i=0;i<ix.length;i+=3)for(let j=0;j<3;j++){
   const delta=shift(3*ix[i]+j);
   assert(Math.abs(delta-shift(3*ix[i+1]+j))<3e-6&&Math.abs(delta-shift(3*ix[i+2]+j))<3e-6,
    "distorted blade");
  }
 }
 assert(roots>0);
 return roots;
}

async function main(){
 const root=path.resolve(process.argv[2]||".");
 const load=name=>import(pathToFileURL(path.join(root,name+".js")));
 const {processAsset,grassRuns}=await load("jobs");
 const api=await load("utatsu-ground");
 const {joinSummit,groundProbe,groundIndex,openFit}=api;
 const {lookoutSound}=await load("acoustics");
 const {fitHerbs,seatHerbs}=await load("grove");
 const {destinations}=await load("destinations");
 const paths=JSON.parse(fs.readFileSync(path.join(root,"../../resources.json"),"utf8"));
 assert(paths.includes("assets/kanazawa/utatsu-ground.js"));
 assert(paths.includes("assets/kanazawa/utatsu-fit.bin"));
 function decode(id,kind,batch){
  const compressed=fs.readFileSync(path.join(root,id));
  return processAsset({id,kind,batch,compressed});
 }
 const [look,plain,fast,plants]=await Promise.all([decode("lookout.bin","lookout",false),
  decode("terrain.bin","utatsu",false),decode("terrain.bin","utatsu",true),decode("grove.bin","raw",false)]);
 assert.deepEqual(plain.summit,fast.summit);
 const patch=joinSummit(look.meshes,plain.summit,look.curb);
 const {position:p,ix}=patch,n=p.length/3;
 // Validate the shipped data against a new bake, including the exact float
 // bits, the source-order collision index and both native draw modes.
 const file=path.resolve(process.argv[3]||path.join(root,"utatsu-fit.bin"));
 const raw=cook({...api,fitHerbs,grassRuns},look,plain.summit,planting(plants));
 const packed=fs.readFileSync(file);
 const bytes=await processAsset({kind:"raw",id:"utatsu-fit.bin",compressed:packed});
 assert.deepEqual(Buffer.from(bytes),raw,"outdated fit data");
 const herbs=planting(plants),unpack=(data,draw=true)=>openFit(data,look,plain.summit,herbs,draw);
 assert.equal(unpack(null),null);assert.equal(unpack(bytes.slice(0,-4)),null);
 const stale=bytes.slice(0);
 new Uint32Array(stale)[1]++;
 assert.equal(unpack(stale),null,"old version accepted");
 new Uint32Array(stale)[1]--;new Uint8Array(stale)[stale.byteLength-1]^=1;
 assert.equal(unpack(stale),null,"payload checksum ignored");
 const save=look.curb[0];look.curb[0]+=.001;
 assert.equal(unpack(bytes),null,"modified curb accepted");look.curb[0]=save;
 const attr=herbs[0].attributes.ink.array;
 attr[3]^=1;assert.equal(unpack(bytes),null,"stale plant accepted");attr[3]^=1;
 const baked=unpack(bytes),unbatched=unpack(bytes,false);
 assert(baked&&unbatched);
 assert.deepEqual(unbatched.draws,{});
 assert.deepEqual(baked.shade,api.groundShade(look));
 const occlusion=(x,z)=>baked.shade[(Math.floor((z+4.5)*32)*512+Math.floor((x+11)*32))*4];
 for(const [x,z] of [[-3.952,-1.447],[-7.145,-2.02],[-1.357,-.446]])assert(occlusion(x,z)>100,"floating fixture");
 assert.equal(occlusion(-1.,1.),0,"contact leaking onto trail");
 assert.deepEqual(unbatched.patch,patch);assert.deepEqual(baked.patch,patch);
 assert.deepEqual(baked.index,groundIndex(patch));assert.deepEqual(baked.normal,normals(patch));
 for(let i=0;i<baked.normal.length;i+=3){
  const a=baked.normal;
  assert(Math.abs(Math.hypot(a[i],a[i+1],a[i+2])-1)<1e-6&&a[i+1]>0,"bad normal");
 }
 const sample=groundProbe(baked.patch,baked.index),sound=lookoutSound(sample);
 const x=i=>p[3*i],y=i=>p[3*i+1],z=i=>p[3*i+2];
 let x0=Infinity,z0=Infinity,x1=-Infinity,z1=-Infinity;
 for(let i=0;i<n;i++){
  assert(Number.isFinite(x(i)+y(i)+z(i)));
  x0=Math.min(x0,x(i));x1=Math.max(x1,x(i));
  z0=Math.min(z0,z(i));z1=Math.max(z1,z(i));
 }
 // A paired edge must appear once in each direction. Only the outer
 // rectangle may be unpaired. Its area also rules out folded-over fill.
 const open=new Set();
 function add(a,b){
  if(!open.delete(b*n+a)){
   assert(!open.has(a*n+b),"duplicated edge");
   open.add(a*n+b);
  }
 }
 let area=0,centres=0;
 for(let t=0;t<ix.length;t+=3){
  const a=ix[t],b=ix[t+1],c=ix[t+2];
  const twice=(z(b)-z(a))*(x(c)-x(a))-(x(b)-x(a))*(z(c)-z(a));
  assert(twice>0,"inverted or collapsed terrain face "+t/3);
  area+=twice/2;
  add(a,b);add(b,c);add(c,a);
  const u=(x(a)+x(b)+x(c))/3,v=(z(a)+z(b)+z(c))/3;
  if(u>=-10&&u<=5&&v>=-4.5&&v<=11){
   const height=sample(u,v);
   assert(height!==null&&Math.abs(height-(y(a)+y(b)+y(c))/3)<1e-6,"ground probe mismatch");
   centres++;
  }
 }
 assert(Math.abs(area-(x1-x0)*(z1-z0))<1e-6,"incomplete ground coverage");
 const boundary=new Map();
 for(const code of open){
  const i=Math.floor(code/n),j=code%n;
  assert((x(i)===x(j)&&(x(i)===x0||x(i)===x1))||
         (z(i)===z(j)&&(z(i)===z0||z(i)===z1)),"open edge inside the lookout");
  boundary.set([x(i),y(i),z(i)].join(),[x(j),y(j),z(j)].join());
 }
 // Check both indexing modes against their actual neighbouring triangles,
 // not just the height samples retained before the draw packets were made.
 function checkRegion(data,batched){
  const levels=new Map(),unmatched=new Map(boundary);
  let shared=0,vertices=0,faces=0;
  for(const c of data.chunks){
   if(c.group!==2)continue;
   const {attrs:{position:v},index}=data.packs[c.pack];
   const begin=batched?vertices:0,end=begin+c.n;
   for(let i=begin;i<end;i++){
    const X=v[3*i],Y=v[3*i+1],Z=v[3*i+2];
    if(X!==c.bounds[0]&&X!==c.bounds[3]&&Z!==c.bounds[2]&&Z!==c.bounds[5])continue;
    const key=X+","+Z;
    if(levels.has(key)){assert.equal(Y,levels.get(key),"crack between survey tiles");shared++;}
    else levels.set(key,Y);
   }
   vertices+=c.n;
   if(c.bounds[3]<x0||c.bounds[0]>x1||c.bounds[5]<z0||c.bounds[2]>z1)continue;
   for(let i=c.start;i<c.start+c.count;i+=3){
    const a=index[i]*3,b=index[i+1]*3,d=index[i+2]*3;
    const X=(v[a]+v[b]+v[d])/3,Z=(v[a+2]+v[b+2]+v[d+2])/3;
    assert(!(X>x0&&X<x1&&Z>z0&&Z<z1),"second ground sheet below the summit");
    faces++;
    for(let l=0;l<3;l++){
     const j=index[i+l]*3;
     if(!(v[j]===x0||v[j]===x1||v[j+2]===z0||v[j+2]===z1))continue;
     const k=index[i+(l+1)%3]*3;
     const from=[v[k],v[k+1],v[k+2]].join(),to=[v[j],v[j+1],v[j+2]].join();
     if(unmatched.get(from)===to)unmatched.delete(from);
    }
   }
  }
  assert(shared>0);
  assert.equal(unmatched.size,0,"summit/terrain gap");
  return {vertices,shared,faces};
 }
 const tiles=checkRegion(plain,false);
 assert.deepEqual(checkRegion(fast,true),tiles);
 const ordered=grassRuns(p,ix);
 assert.deepEqual(baked.draws[0],ordered);
 for(const m of look.meshes)if(m.id===20||m.id===21){
  assert.deepEqual(baked.draws[m.id],grassRuns(m.position,m.ix),"blade culling changed");
 }
 assert.equal(ordered.runs.offsets.at(-1),ix.length);
 const visits=new Uint8Array(n);
 for(let j=0;j<ordered.runs.offsets.length-1;j++){
  const {offsets,boxes}=ordered.runs;
  for(let a=offsets[j];a<offsets[j+1];a++){
   const i=ordered.ix[a];visits[i]=1;
   for(let k=0;k<3;k++)assert(p[i*3+k]>=boxes[6*j+k]&&p[i*3+k]<=boxes[6*j+k+3],"clipped vertex");
  }
 }
 assert(visits.every(Boolean));
 let checked=0,step=0;
 for(let j=0;j<=740;j++){
  const v=-4+j*.02;
  let previous;
  for(let i=0;i<=730;i++){
   const u=-9.93+i*.02;
   const t=(u+10.5)*8,k=Math.floor(t),edge=look.curb[k]+(t-k)*(look.curb[k+1]-look.curb[k]);
   if(v<edge+.244){previous=undefined;continue;}
   const h=sample(u,v);
   assert(Number.isFinite(h),"missing step");
   if(previous!==undefined)step=Math.max(step,Math.abs(h-previous));
   step=Math.max(step,Math.abs(h-sample(u,v+.02)));
   checked++;previous=h;
  }
 }
 assert(step<.025,"step on the lawn");
 for(const {pose:[u,v,,,height]} of Object.values(destinations.utatsu.views)){
  assert(Math.abs(sample(u,v)-height)<.0001,"teleport height");
 }
 const pathMesh=look.meshes.find(m=>m.id===18),cols=pathMesh.ix[1];
 for(let i=0;i<cols;i++){
  const a=i*3,b=a+pathMesh.position.length-cols*3;
  const x=(pathMesh.position[a]+pathMesh.position[b])*.5,z=(pathMesh.position[a+2]+pathMesh.position[b+2])*.5;
  assert.equal(sound.surface(x,z),40,"broken clay strip");
 }
 for(const [x,z] of [[-9.02,7.63],[-6.49,6.98],[4.5,3.04],[5.64,6.2]])assert.equal(sound.surface(x,z),40);
 for(const [x,z] of [[-1.1,1.3],[1.1,5.38],[-6.5,1],[.24,8.8]])assert.equal(sound.surface(x,z),48);
 const trees=await decode("grove.bin","grove",false);
 const roots=checkPlants(plants,fitHerbs,sample,seatHerbs,baked.seats,trees);
 console.log("Exact grove sectors",trees.groups.length);
 console.log(JSON.stringify({triangles:ix.length/3,area,centres,perimeter:boundary.size,tiles,roots,checked,maxStepMm:1000*step,fitBytes:packed.length,spans:baked.seats.counts.length}));
}
main().catch(e=>{console.error(e);process.exitCode=1;});
