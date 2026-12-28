// Real renderer, atlas and worker. Verify GPU and JS reuse separately.
const wait=ms=>new Promise(done=>setTimeout(done,ms));
const expect=(ok,message)=>{if(!ok)throw Error(message);};
// Read native return fields in the completion callback. By the next
// timer tick a new request may own (and have cleared) the shared header.
const verify={started:false,low:false,frame(){
 this.low=!!ui[273];
 this.glass=ui[275];this.local=ui[230];
},original(){}};
async function until(fn,ms=50000){
 const start=performance.now();
 while(!fn()){if(performance.now()-start>ms)throw Error("Timed out "+fn);await wait(10);}
}
async function compareMesh(world){
 // With WebGPU and PBO there can always be another frame queued at the
 // native completion callback. Let both stages drain before reusing the
 // shared geometry tail, with a timeout in case the producer stalls.
 verify.drain=true;
 try{
  await until(()=>!busy&&!transfers.length);
  const control=ui.slice();
  try{
   expect(geometry(world,false),"missing geometry");
   const n=ui[224],v=ui[274];
   expect(v>0,"walk has no indexed build: "+world.name);
   const p=new Float32Array(mem,meshStart,3*v).slice();
   const ix=new Uint32Array(mem,meshStart+12*v,3*n).slice();
   const colors=new Uint32Array(mem,meshStart+36*maxTriangles,n);
   const original=colors.slice();
   expect(geometry(world,false,true)&&ui[224]===n&&!ui[274],"triangle count changed");
   const full=new Float32Array(mem,meshStart,n*9);
   for(let i=0;i<n;i++){
    if(colors[i]!==original[i])throw Error("paint "+i);
    for(let j=i*3;j<i*3+3;j++){
     const t=ix[j]*3,s=j*3;
     if(full[s]!==p[t]||full[s+1]!==p[t+1]||full[s+2]!==p[t+2])throw Error("vertex "+j);
    }
   }
   log("Indexed geometry match "+world.name+" triangles="+n+" bytes="+(12*v+16*n)+" retained="+n*4);
  }finally{ui.set(control);}
 }finally{verify.drain=false;me=true;}
}
async function visit(name,shot,hover=false){
 if(hover){walks.preview(name);await wait(870);}
 const begin=performance.now();
 await tripGo(name,shot);
 const load=performance.now()-begin;
 const initial=shown,walk=kanazawa;
 expect((name==="campus"&&!walk)||(walk&&(walk.id??"utatsu")===name),"travel "+name);
 me=true;
 await until(()=>shown>=initial+3&&(walk?outside===walk.scene&&verify.local:!verify.local));
 expect(walk?verify.glass===0:verify.glass>0,"wrong glass count after returning to "+name+" "+verify.glass);
 log("Travel "+name+" setup="+load.toFixed(1)+" ms three frames="+(performance.now()-begin).toFixed(1)+
   " keys="+[activeWalkKey,priorWalkKey]+" glass="+verify.glass+" timing="+JSON.stringify(walk?.scene.userData.preparation));
 return walk;
}
async function run(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>=5,150000);
 verify.started=true;
 // The native response may trim a parked walk synchronously, before
 // verify.frame() gets control. Attribute each release to its own budget.
 const budget=walks.budget;
 walks.budget=tight=>{verify.low=tight;budget(tight);};
 campusWeather.choose("cycle",false);campusWeather.choose("sky","sun");campusWeather.advance(0,true);
 // Pass over a large destination without entering it. The next hover must
 // release the previous worker instead of claiming its decoded arrays.
 walks.prime();walks.preview("omicho");await wait(295);
 await checkStation();
 await checkPark();
 await checkMarket();
 await visit("campus");log("Walk cache complete");send("exit");
}
// Keep a ticket rather than holding the entire scene graph in a suspended
// async function. A new mesh is valid only if the previous instance was
// actually disposed while the native budget was low, and got a fresh key.
const watched=new WeakMap();
function remember(walk,earlier,changed=false){
 const key=activeWalkKey,id=walk.id??"utatsu";
 expect(key&&walkStates.get(walk.scene)?.token===key,"inactive walk key "+id);
 let mark=watched.get(walk);
 if(earlier){
  if(mark===earlier){
   expect(!mark.disposed&&(changed?key!==mark.key:key===mark.key),"stale walk key "+id);
   log("Walk retained "+id+" key="+key+" updated="+changed);
  }else{
   expect(earlier.disposed&&earlier.pressure&&earlier.key!==key,"unforced walk eviction "+id);
   log("Walk reloaded under memory pressure "+id+" keys="+earlier.key+","+key);
  }
 }
 if(!mark){
  const dispose=walk.dispose;
  mark={};watched.set(walk,mark);
  walk.dispose=function(){
   expect(!mark.disposed,"duplicate disposal "+id);
   mark.disposed=true;mark.pressure=verify.low;
   dispose.call(this);
  };
 }
 mark.key=key;
 return mark;
}
async function checkStation(){
 let station=remember(await visit("station","gate",true));
 await compareMesh(kanazawa.scene);
 let garden=remember(await visit("kenrokuen","oldpine",true));
 expect(garden.key!==station.key,"duplicate walk key");
 station=remember(await visit("station","gate"),station);
 garden=remember(await visit("kenrokuen","stream"),garden);
 await visit("campus");
 garden=remember(await visit("kenrokuen","stream"),garden);
 station=remember(await visit("station","gate"),station);
 await visit("campus");
 remember(await visit("kenrokuen","stream"),garden);
 // A changed mesh must miss even on machines that cannot keep two scenes.
 station=remember(await visit("station","gate"),station);
 changeIndex(kanazawa.scene);
 await visit("campus");
 remember(await visit("station"),station,true);
 await visit("campus");
}
function changeIndex(scene){
 const part=scene.children.find(m=>!m.userData.noShadow&&m.material?.userData?.depth&&m.geometry?.index);
 const saved=walkStates.get(scene);
 expect(saved&&campusState(scene,saved),"missing geometry signature");
 const transform=part.matrixWorld.elements,x=transform[12];
 try{
  transform[12]=x+1;
  expect(!campusState(scene,saved),"stale walk transform");
 }finally{transform[12]=x;}
 expect(campusState(scene,saved),"failed to restore transform");
 part.geometry.index.needsUpdate=true;
 expect(!campusState(scene,saved)&&!reuseWalk(scene),"stale mesh version");
}
async function checkPark(){
 const park=remember(await visit("utatsu",null,true));
 expect(kanazawa.scene.userData.utatsuFit,"unbaked terrain path");
 await compareMesh(kanazawa.scene);
 await visit("campus");
 remember(await visit("utatsu"),park);
 expect(kanazawa.scene.userData.utatsuFit,"unbaked terrain after return");
 const trees=kanazawa.scene.children.find(m=>m.material?.uniforms?.leafMass)?.material.uniforms;
 const city=await visit("omicho","oden",true);
 const market=city.scene.userData.lightingUniforms;
 for(const [a,b] of [["bark","bark"],["leafMass","foliage"],["leafSpray","sprays"]])
  expect(trees?.[a].value&&trees[a].value===market[b].value,"duplicate canopy map "+a);
}
async function checkMarket(){
 const city=remember(kanazawa);
 expect(kanazawa.scene.children.filter(m=>m.userData.pendant).length===2&&
  kanazawa.scene.children.some(m=>m.userData.coldMist),"market attachments");
 // These are positions in the active mesh, so even low memory cannot evict it.
 for(const [place,view] of [["hirai","bowl"],["maki","grapes"]]){
  const shop=await visit(place,view);
  expect(watched.get(shop)===city&&activeWalkKey===city.key,"market local jumps");
 }
 const street=await visit("higashi","avenue",true);
 expect(street.scene.children.filter(m=>m.userData.pendant).length===2,"street lamps");
 const market=remember(await visit("omicho"),city);
 await compareMesh(kanazawa.scene);
 await visit("campus");
 walks.budget(true);
 expect(market.disposed&&market.pressure,"walk not released on memory pressure");
 remember(await visit("omicho"),market);
}
if(test)setTimeout(()=>run().catch(e=>{log("FAIL "+e.stack);send("exit");}),1100);
