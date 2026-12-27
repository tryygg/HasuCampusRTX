// Cross-check the same index, UI image resolver and light selection used in the game.
// node check_atlas.cjs <path to assets/kanazawa>
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const zlib = require("node:zlib");
const {pathToFileURL} = require("node:url");

async function main(){
 const root = path.resolve(process.argv[2] || ".");
 const data = path.resolve(root,"../..");
 const files = new Set(JSON.parse(fs.readFileSync(path.join(data,"resources.json"),"utf8")));
 const moduleURL = file=>pathToFileURL(path.join(root,file)).href;
 const {destinations,tripImage} = await import(moduleURL("atlas.js"));
 const {chapters} = await import(moduleURL("destinations.js"));
 const {makeLightRig} = await import(moduleURL("lighting.js"));
 const source=fs.readFileSync(path.join(root,"streets.js"),"utf8");
 const stops=new Function(source.slice(source.indexOf("function marketStops("),source.indexOf("function marketLocation("))+";return marketStops")();
 let market;
 const entries=Object.entries(destinations), photos=new Set(), seen=new Set();
 let views=0;
 function checkPhoto(key,view){
  const src=tripImage(key,view);
  assert(files.has(src),src+" missing from manifest");
  if(photos.has(src))return;
  const image=fs.readFileSync(path.join(data,src));
  assert.equal(image.toString("ascii",0,4),"RIFF",src);
  assert.equal(image.toString("ascii",8,12),"WEBP",src);
  assert.equal(image.readUInt32LE(4)+8,image.length,src);
  photos.add(src);
 }
 for(const [n,group] of Object.entries(chapters)){
  for(const [key,ep] of Object.entries(group)){
   assert(destinations[key]&&ep,n+" missing "+key);
   seen.add(key);
  }
 }
 for(const [key,d] of entries){
  assert(seen.has(key),key+" no episode");
  assert(d.name.length===4&&d.name.every(s=>s.length===2&&s.every(x=>x?.trim())),key+" i18n");
  let scene;
  if(key!=="utatsu"){
   const linked=key==="hirai"||key==="maki";
   const file=linked?"omicho":key;
   if(file==="omicho"&&market)scene=market;
   else{
    const bytes=zlib.gunzipSync(fs.readFileSync(path.join(root,file+".bin")));
    scene=JSON.parse(bytes.subarray(4,4+bytes.readUInt32LE(0)));
    if(file==="omicho")market=scene;
   }
   if(linked){
    const shop=stops(scene).get(key);
    assert(shop,"Missing market shop "+key);
    scene={...scene,...shop};
   }
   const rig=makeLightRig(scene.lights);
   assert(rig.count>0,key+" missing lights");
   const [x,z,a,,y]=scene.pose;
   const near=rig.choose({x,y:y+1.6,z},{x:-Math.sin(a),y:0,z:-Math.cos(a)});
   assert(near.length&&near.length<=20,key+" invalid light rig");
   for(const l of near)assert(l.r>0&&l.rgb.every(Number.isFinite)&&l.energy>0,key+" invalid lamp");
  }
  checkPhoto(key);
  for(const [name,view] of Object.entries(d.views)){
   assert.equal(view.name.length,4,key+" "+name);
   assert(view.name.every(x=>x?.trim()),key+" "+name+" i18n");
   const target=view.pose??scene?.views?.[name];
   assert(target?.length===5&&target.every(Number.isFinite),key+" invalid shot "+name);
   if(view.fov!=null)assert(view.fov>0&&view.fov<150,name+" fov");
   checkPhoto(key,name);views++;
  }
 }
 for(const filename of fs.readdirSync(root,{recursive:true})){
  if(!/\.(js|webp|bin|woff2)$/i.test(filename))continue;
  const name="assets/kanazawa/"+filename.split(path.sep).join("/");
  assert(files.has(name),"Not in resources.json "+name);
  if(name.endsWith(".webp"))assert(photos.has(name),"Unused image "+name);
 }
 // A powerful, in-view lamp should beat a dimmer one nearer to the camera.
 const rig=makeLightRig([[0,0,4,1,.2,.2,.2],[0,0,-6,9,1,.7,.5],[0,0,1,4,.4,.9,.4],[0,0,-122,8,6,5,4]],2);
 const first=rig.choose({x:0,y:0,z:0},{x:0,y:0,z:-1});
 assert.deepEqual(first.map(x=>x.id),[1,2]);
 assert.strictEqual(first,rig.choose({x:.15,y:0,z:0},{x:.01,y:0,z:-.99995}));
 assert.equal(rig.choose({x:0,y:0,z:0},{x:0,y:0,z:1})[0].id,2);
 console.log("Atlas OK",entries.length,"destinations,",views,"named cameras,",photos.size,"previews");
}
main().catch(e=>{console.error(e);process.exitCode=1;});
