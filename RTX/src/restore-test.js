// Isolated --test process. Exercise both GL loss between scheduled frames
// and GPU data recovery after Three.js has allocated new programs and FBOs.
const verify={
 started:false,textureTest:true,steps:0,original(){},frame(){this.steps++;},
 syncWeather(){
  const {wxLand,wxWind}=campusWeather.uniforms;
  wxLand.value[3]=17.5;wxWind.value.set([.63,.425,.76,12]);
 }
};
const wait=ms=>new Promise(done=>setTimeout(done,ms));
async function until(check,limit=90000){
 const start=performance.now();
 while(!check()){
  if(performance.now()-start>limit)throw Error("Timed out "+check);
  await wait(26);
 }
}
function advance(n){
 const end=verify.steps+n;
 return until(()=>verify.steps>=end);
}
// The GPU reader checks both full planes on the first frame after reset.
// Save its existing WebGL reference instead of adding another readback.
async function pixels(){
 let frame;
 const finish=texture.finish;
 try{
  texture.finish=()=>{
   const slot=finish();
   if(slot?.check&&!frame)frame=[slot.check[0],slot.check[1]];
   return slot;
  };
  me=true;texture.reset();await until(()=>!!frame);await advance(3);
  if(!direct||!texture.active||mode!==1)throw Error("Transport changed");
  return frame;
 }finally{texture.finish=finish;}
}
function compare(id,before,after){
 for(let layer=0;layer<2;layer++){
  const a=before[layer],b=after[layer];
  if(a.length!==W*H*4||b.length!==a.length)throw Error("Unexpected plane size");
  let sum=0,large=0,max=0;
  for(let j=0;j<a.length;j++){
   const change=Math.abs(a[j]-b[j]);
   sum+=change;large+=change>1;max=Math.max(max,change);
  }
  const mean=sum/a.length;
  log("Recovery pixels "+id+" "+(layer?"depth":"colour")+" bytes="+a.length+
      " mean="+mean.toFixed(6)+" max="+max+" above1="+large);
  // Different shader compiles can shift edges by one subpixel. Bound both
  // the number of affected samples and the aggregate energy of the change.
  if(mean>(layer?.015:.02)||large>.0006*a.length)throw Error("Changed render "+id);
 }
}
async function exercise(id){
 setMode(1);await advance(12);
 const tick=yR,hold=performance.now();
 const walk=kanazawa,render=walk?.render;
 const effects=campusWeather.effects,record=effects.record;
 let surveys=0;
 if(id==="utatsu")effects.record=function(...args){surveys++;return record.apply(this,args);};
 try{
  // Stop the simulation clock only while taking the paired frames.
  yR=()=>{me=true;E2=hold;tick(hold);};
  if(walk){
   walk.render=function(...args){
    const old=Object.getOwnPropertyDescriptor(performance,"now");
    try{performance.now=()=>17500;return render.apply(this,args);}
    finally{if(old)Object.defineProperty(performance,"now",old);else delete performance.now;}
   };
   walk.changeTime("day");
  }
  await advance(12);
  const ref=await pixels();
  compare(id+" reference",ref,await pixels());
  for(let i=1;i<=2;i++){
   const previous=surveys;
   const ext=Ve.getContext().getExtension("WEBGL_lose_context");
   if(!ext)throw Error("Missing WEBGL_lose_context");
   ext.loseContext();await until(()=>Dd);await wait(420);ext.restoreContext();
   await until(()=>!contextUnavailable());await advance(9);
   compare(id+" "+i,ref,await pixels());
   if(id==="utatsu"){
    if(surveys<=previous)throw Error("Shelter not refreshed after reset");
    log("Snow shelter refreshed "+i);
   }
   if(walk?kanazawa!==walk:kt?.key!==id)throw Error("Wrong location "+id);
  }
 }finally{
  effects.record=record;yR=tick;E2=performance.now();
  if(walk)walk.render=render;
 }
}
// One missing plane should discard a single pair. Give the producer a
// good pair in between to show that recovery is not a one-shot exception.
async function checkLatePair(){
 for(const lost of [0,1]){
  texture.reset();
  verify.skipPlane=plane=>{
   if(plane!==lost)return false;
   delete verify.skipPlane;
   return true;
  };
  me=true;
  await until(()=>!verify.skipPlane);
  await advance(5);
  if(!direct||!texture.active||mode!==1)throw Error("Dropped to CPU upload");
  log("Recovered missing plane "+lost);
 }
}
async function runRestore(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>=5,150000);
 if(!direct||!texture.active)throw Error("DXGI and GPU texture input required");
 verify.started=true;
 campusWeather.choose("cycle",false);campusWeather.choose("sky","sun");
 campusWeather.choose("season","summer");campusWeather.advance(0,true);
 if(kt?.key!=="classroom"){co.show("day");hR("classroom");}
 await until(()=>kt?.key==="classroom"&&inside);await exercise("classroom");await checkLatePair();
 for(const [name,shot] of [["station","gate"],["utatsu","bench"]]){
  // Keep the camera still across recovery. Spring petals in fair weather and
  // winter snow both sample the cached shelter map at the current tile.
  campusWeather.choose("season",name==="utatsu"?"winter":"spring");
  campusWeather.choose("sky",name==="utatsu"?"snow":"sun");
  campusWeather.advance(0,true);campusWeather.advance(30);
  await tripGo(name,shot);
  if(!kanazawa||(kanazawa.id??"utatsu")!==name)throw Error("Load "+name);
  await exercise(name);
 }
 log("Context recovery complete");send("exit");
}
if(test)setTimeout(()=>runRestore().catch(e=>{log("FAIL "+e.stack);send("exit");}),1200);
