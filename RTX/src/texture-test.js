// Run in an isolated --test process with either display path.
// Compare every byte on both actual WebGL planes, including surface tags.
const verify={started:false,textureTest:true,original(){},frame(){}};
const delay=ms=>new Promise(r=>setTimeout(r,ms));
async function until(check){
 const start=performance.now();
 while(!check()){
  if(performance.now()-start>(verify.started?55000:125000))throw Error("Timeout "+String(check));
  await delay(24);
 }
}
// Exercise a late first CPU upload and both mapped banks. The real texture
// streams stay registered while the test alternates producers at frame cuts.
async function testHandoff(){
 const active=Object.getOwnPropertyDescriptor(texture,"active"),frame=verify.frame;
 const banks=new Set();
 let gpu=true,turn=0,left=5,done=false,failed=false;
 Object.defineProperty(texture,"active",{get:()=>gpu&&active.get()});
 try{
  verify.frame=()=>{
   if(done||failed)return;
   if(!mode||!direct||!active.get()){failed=true;return;}
   if(--left>0)return;
   if(gpu)banks.add(ui[1023]);
   if(turn===20){done=true;return;}
   gpu=!gpu;turn++;left=gpu?4:7;
   invalidate();texture.reset();me=true;
  };
  await until(()=>done||failed);
 }finally{
  verify.frame=frame;
  Object.defineProperty(texture,"active",active);
 }
 if(failed)throw Error("Lost GPU output during input change");
 // A runtime without mapped heaps always stages through bank zero.
 if((banks.size>1||!banks.has(0))&&(!banks.has(4096)||!banks.has(268435456)))throw Error("Did not exercise both mapped banks");
 log("Input handoffs "+turn+" banks="+[...banks]);
}
async function testTransfer(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>5);
 const wasDirect=direct;
 log("Testing output "+(direct?"DXGI":"WebGL2"));
 if(!texture.active)throw Error("GPU texture stream not available");
 verify.started=true;
 campusWeather.choose("cycle",false);
 campusWeather.choose("season","summer");campusWeather.choose("sky","sun");
 campusWeather.advance(0,true);
 for(const [id,m,view] of [
  ["stage",3],["pier",2],["classroom",3],["station",2,"gate"],
  ["saigawa",3,"deck"],["kenrokuen",2,"lantern"],["aquarium",3,"tunnel"],["campus",1]
 ]){
  if(id==="stage"||id==="pier"||id==="classroom"){
   co.show(id==="stage"?"night":"day");hR(id);
   if(id==="classroom")await until(()=>!!kt&&!!inside);
  }else{
   if(kt)hR("stage");
   await tripGo(id,view);
   if(id!=="campus"){
    if(kanazawa?.id!==id)throw Error("Load failed "+id);
    kanazawa.changeTime(id==="saigawa"?"night":"day");
   }
  }
  setMode(m);
  await until(()=>shown>4);
  invalidate();texture.reset();me=true;
  const start=shown;await until(()=>shown>start+5);
  if(direct!==wasDirect||!texture.active)throw Error("Transfer fallback at "+id);
  log("Exact GPU planes "+id+" "+W+"x"+H);
 }
 setMode(3);await until(()=>shown>10);
 await testHandoff();
 // A simulated reader loss must not turn off lighting or show a stale frame.
 texture.disable("test release");const last=shown;await until(()=>reader.active&&shown>last+12);
 if(direct!==wasDirect||!mode||texture.active)throw Error("Texture recovery failed");
 log("WebGPU recovery complete");reader.disable("test release");const lastPBO=shown;await until(()=>shown>lastPBO+7);
 if(direct!==wasDirect||!mode||reader.active)throw Error("PBO recovery failed");
 log("PBO recovery complete");send("exit");
}
if(test)setTimeout(()=>testTransfer().catch(e=>{log("FAIL "+e.stack);send("exit");}),1350);
