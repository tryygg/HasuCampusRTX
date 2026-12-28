// Run the same surface preparation as the game with and without WEBGL_multi_draw.
// node --expose-gc check_surfaces.mjs <assets/kanazawa> [--all]
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {join,resolve} from "node:path";
import {pathToFileURL} from "node:url";
const root=resolve(process.argv[2]);
const moduleURL=name=>pathToFileURL(join(root,name+".js"));
const bytes=id=>readFileSync(join(root,id+".bin"));
const {destinations}=await import(moduleURL("atlas"));
const {processAsset,installMeshes}=await import(moduleURL("jobs"));
const {prepareSurfaces}=await import(moduleURL("street-surfaces"));
class Texture {
 constructor(data,w,h){this.data=data;this.w=w;this.h=h;}
}

// Exercise the actual ownership handoff without a WebGL context. One
// packet can contain many geometries pointing into the same typed arrays.
class Geometry {
 constructor(){this.userData={};}
 computeBoundingBox(){
  const point={fromArray(){}};
  this.boundingBox={min:point,max:point,getCenter(){}};
 }
 computeBoundingSphere(){this.boundingSphere={};}
 setDrawRange(){}
 setAttribute(){}
 setIndex(){}
}
let released=0,rounds=0;
function checkStorage(packet,id){
 const sizes=new Map();
 for(const pack of packet.packs)for(const array of [pack.index,...Object.values(pack.attrs)]){
  sizes.set(array.buffer,array.buffer.byteLength);
 }
 let draws=0;
 const release=installMeshes(packet,Geometry,class {},()=>draws++);
 assert.equal(draws,packet.chunks.length,id);
 for(const [buffer,size] of sizes)assert.equal(buffer.byteLength,size,id);
 release();release();
 for(const [buffer,size] of sizes){
  const reclaim=size>=65536&&typeof buffer.transfer==="function";
  assert.equal(buffer.byteLength,reclaim?0:size,id);
  released+=size-buffer.byteLength;
 }
 rounds++;
}

// Compare against the maki() placement formula in market.py, in market coordinates.
// The tray top is 14 mm above the counter. A floor or countertop shadow
// alone will not touch the cup even if the projected silhouette is correct.
function checkCups([x,y,z,a],mapping,{w,h,data}){
 const [sx,sz,tx,tz]=mapping,c=Math.cos(a),s=Math.sin(a);
 for(let row=0;row<2;row++)for(let i=0;i<10;i++){
  const u=(i-4.5)*.243,v=.523+.461*row+.017*Math.cos(i*2+row);
  const X=x+u*c+v*s,Z=z-u*s+v*c;
  let strongest=0;
  for(let j=0;j<40;j++){
   const x1=X+.054*Math.cos(j*Math.PI/20),z1=Z+.054*Math.sin(j*Math.PI/20);
   const at=4*(Math.floor((sx*x1+tx)*w)+w*Math.floor((sz*z1+tz)*h));
   const level=(256*data[at]+data[at+1])/2048-8;
   assert.equal(data[at+3],255,"missing tray at cup "+[i,row]);
   assert(Math.abs(level-y-.830)<.001,"wrong tray height at cup "+[i,row]);
   strongest=Math.max(strongest,data[at+2]);
  }
  assert(strongest>0,"no contact at cup "+[i,row]);
 }
}

async function prepare(id,batch){
 const fittings=id==="omicho"||id==="higashi"?bytes(id+"-attachments"):null;
 const packet=await processAsset({kind:"walk",id,batch,fittings,compressed:bytes(id)});
 const areas=new Float32Array(8),uv=new Float32Array(8);
 const uniforms={tableAreas:{value:areas},tableCoords:{value:uv},tableContact:{value:null}};
 const textures=[];
 prepareSurfaces(packet,uniforms,textures,Texture,1);
 const mask=uniforms.tableContact.value;
 assert.equal(uniforms.tableAreas.value,areas);
 assert.equal(uniforms.tableCoords.value,uv);
 assert.equal(!!mask,uv[0]>0,id);
 if(["omicho","maki","oshizushi","yanagi"].includes(id))assert(mask,id+" missing mask");
 assert.equal(textures.length,mask?1:0,id);
 if(mask){
  assert.equal(mask,textures[0]);
  assert.equal(mask.data.length,4*mask.w*mask.h);
  if(id==="omicho")checkCups(packet.meta.shopOrigins.maki,uv,mask);
  if(id!=="omicho"&&id!=="maki"){
   for(let i=3;i<mask.data.length;i+=4)if(mask.data[i])assert.fail(id+" unexpected metal receiver");
  }
 }
 checkStorage(packet,id);
 if(mask)assert.equal(mask.data.length,4*mask.w*mask.h,"contact atlas detached with "+id);
 return {areas,uv,mask};
}
const keys=process.argv.includes("--all")?Object.keys(destinations).filter(id=>id!=="utatsu"):
 ["omicho","maki","oshizushi","yanagi","yuzen","ootsuka","ritsuka","station"];
let masks=0;
for(const id of keys){
 const batch=await prepare(id,true);global.gc?.();
 const direct=await prepare(id,false);global.gc?.();
 assert.deepEqual(batch,direct,"contact atlas changed with batching at "+id);
 if(batch.mask)masks++;
}
console.log("Contact surfaces OK",keys.length,"packs,",masks,"masks, 20 cups in both modes");
if(process.argv.includes("--all")){
 for(const [file,kind] of [["district","region"],["terrain","utatsu"]]){
  for(const batch of [true,false]){
   const packet=await processAsset({kind,id:file+".bin",batch,compressed:bytes(file)});
   checkStorage(packet,file);
   global.gc?.();
  }
 }
}
console.log("Packet ownership OK",rounds,"packets,",released,"bytes released");
