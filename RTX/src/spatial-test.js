// Paired draws in one task keep sun, camera, weather and animated geometry
// identical. Include depth, cutout foliage, water and reflection passes.
const allViews=false;
let mipCount=0;
const verify={started:false,original(){},frame(){},matchFoliage(image,mips){
 const t=RE({image}),ref=t.mipmaps;
 if(ref.length!==mips.length)throw Error("Foliage mip count");
 for(const [i,level] of mips.entries()){
  const expected=ref[i],a=expected.data,b=level.data;
  if(expected.width!==level.width||expected.height!==level.height||a.length!==b.length)throw Error("Foliage shape");
  for(let k=0;k<a.length;k++)if(a[k]!==b[k])throw Error("Foliage alpha/color at level "+i+" byte "+k);
 }
 zv(t);t.dispose();mipCount++;
 log("Exact foliage mips "+mipCount+" "+image.width+"x"+image.height+" levels="+mips.length);
}};
const pause=ms=>new Promise(r=>setTimeout(r,ms));
async function until(ok){
 const t=performance.now();
 while(!ok()){
  if(performance.now()-t>115000)throw Error("Timed out");
  await pause(32);
 }
}
let a,b,c;
function difference(first,second){
 let color=0,depth=0,max=0;
 for(let i=0;i<first.length;i++){
  if(first[i]===second[i])continue;
  if(i>=W*H){depth++;continue;}
  color++;
  for(let j=0;j<=24;j+=8)max=Math.max(max,Math.abs((first[i]>>>j&255)-(second[i]>>>j&255)));
 }
 return {color,depth,max};
}
function pair(name,select){
 const draw=campusRTX.multiDraw,now=performance.now;
 const old=Ve.render,gl=Ve.getContext();
 if(!a||a.length!==2*W*H){
  a=new Uint32Array(2*W*H);b=new Uint32Array(a.length);c=new Uint32Array(a.length);
 }
 let calls=0,tris=0;
 function render(target,enabled){
  const bytes=new Uint8Array(target.buffer);
  const probe={record(scene,z,mask){depthRef=z;paintRef=mask;}};
  if(select)select(enabled);
  campusRTX.multiDraw=(enabled||select)?draw:()=>false;
  kanazawa.changeTime(kanazawa.time);
  calls=tris=0;
  kanazawa.withSun(Wt,()=>kanazawa.render(probe));
  gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,bytes);
  const metrics=[calls,tris];
  packDepth(null,()=>gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,bytes,4*W*H));
  return metrics;
 }
 let before,after,sameA,sameB;
 const Clock=globalThis.Date,wallTime=Clock.now();
 try{
  performance.now=()=>27182.81;
  // The station fountain alternates between its message and local time.
  // A ten-second boundary must not turn into a false culling difference.
  globalThis.Date=class extends Clock{
   constructor(...args){super(...(args.length?args:[wallTime]));}
   static now(){return wallTime;}
  };
  Ve.render=function(scene,camera){
   const ret=old.call(this,scene,camera);
   if(camera===oe){calls+=Ve.info.render.calls;tris+=Ve.info.render.triangles;}
   return ret;
  };
  render(c,false);before=render(a,false);sameA=difference(c,a);
  after=render(b,true);render(c,true);sameB=difference(c,b);
 }finally{globalThis.Date=Clock;performance.now=now;Ve.render=old;campusRTX.multiDraw=draw;me=true;}
 const {color,depth,max}=difference(a,b);
 log("BATCH "+name+" "+before+" -> "+after+" color="+color+" depth="+depth+" max="+max+" repeated="+sameA.color+","+sameB.color);
 // Some drivers vary by 1/255 on repeated draws. Keep a fixed upper bound
 // (20 ppm) even when the two control renders are themselves noisy.
 if(depth||sameA.depth||sameB.depth||max>1||color>Math.ceil(W*H*.00002))throw Error("Pixels changed "+name);
 if(after[0]>before[0]||after[1]>before[1])throw Error("Extra draws "+name);
 return after[0]<before[0];
}
// A program may be shared by two shops, but its contact mask and mapping
// must belong to the current scene, including on a warm-compiled material.
function checkContactBindings(id,scene){
 const u=scene.userData.lightingUniforms;
 const hasMask=u.tableCoords.value[0]>0;
 if(hasMask!==!!u.tableContact.value)throw Error("Contact atlas "+id);
 if(!hasMask&&(id==="oshizushi"||id==="yanagi"))throw Error("Missing table "+id);
 const materials=new Set();
 for(const child of scene.children)if(child.userData.group)materials.add(child.material);
 if(!materials.size)throw Error("Empty street "+id);
 for(const mat of materials){
  for(const key of ["tableAreas","tableCoords","tableContact"]){
   if(!u[key]||mat.uniforms[key]!==u[key])throw Error("Stale "+key+" in "+id);
  }
 }
 log("Contact bindings "+id+" materials="+materials.size+" mask="+hasMask);
}
async function testRanges(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>4);
 verify.started=true;
 campusWeather.choose("cycle",false);
 if(typeof testGrass==="function")return testGrass();
 if(typeof testMirror==="function")return testMirror();
 let reduced=0;
 const checked=new Set();
 if(mipCount!==7)throw Error("Missing foliage checks");
 const rows=[
  ["utatsu","dusk"],["utatsu","day","snow"],["station","night","sun","gate"],
  ["kenrokuen","day","snow","lantern"],["saigawa","night","rain","deck"],
  ["aquarium","day","sun","tunnel"],["omicho","day","sun","oden"],
  ["tedori","day"],["ohno","day"],["karakuri","day"],["masuho","day"]];
 for(const id of Object.keys(tripStops))if(!rows.some(row=>row[0]===id))rows.push([id,"night"]);
 if(allViews){
  rows.length=0;
  for(const [id,place] of Object.entries(tripStops)){
   for(const pose of Object.keys(place.views)){
    const i=rows.length;
    rows.push([id,["day","dusk","night","morning"][i%4],["sun","snow","rain"][i%3],pose]);
   }
  }
 }
 for(const [id,t,sky="sun",pose] of rows){
  campusWeather.choose("season",sky==="snow"?"winter":"summer");campusWeather.choose("sky",sky);
  campusWeather.advance(0,true);campusWeather.advance(65);
  await tripGo(id,pose);
  if(!kanazawa||(kanazawa.id??"utatsu")!==id)throw Error("Load "+id);
  if(id!=="utatsu"&&!checked.has(id)){
   checkContactBindings(id,kanazawa.scene);checked.add(id);
  }
  kanazawa.changeTime(t);
  setMode(1);await until(()=>shown>7);
  reduced+=pair(allViews?id+"-"+pose+"-"+t:id+"-"+t);
 }
 if(reduced<10)throw Error("Multi-draw not active");
 log("BATCH DONE reduced="+reduced+" scenes="+rows.length);send("exit");
}
if(test)setTimeout(()=>testRanges().catch(e=>{log("FAIL "+e.stack);send("exit");}),1100);
