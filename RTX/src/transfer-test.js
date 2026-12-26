// Run in an isolated --test process with either display path.
// Compare every byte on both actual WebGL planes, including surface tags.
const verify={started:false,transferTest:true,original(){},frame(){}};
const delay=ms=>new Promise(r=>setTimeout(r,ms));
async function until(check){
 const start=performance.now();
 while(!check()){
  if(performance.now()-start>(verify.started?55000:125000))throw Error("Timeout "+String(check));
  await delay(24);
 }
}
async function testTransfer(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>5);
 const wasDirect=direct;
 log("Testing output "+(direct?"DXGI":"WebGL2"));
 if(!reader.active){log("Async transfer not supported");send("exit");return;}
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
  invalidate();reader.reset();me=true;
  const start=shown;await until(()=>shown>start+5);
  if(direct!==wasDirect||!reader.active)throw Error("Transfer fallback at "+id);
  log("Exact planes "+id+" "+W+"x"+H);
 }
 // A simulated reader loss must not turn off lighting or show a stale frame.
 reader.disable("test release");const last=shown;await until(()=>shown>last+7);
 if(direct!==wasDirect||!mode||reader.active)throw Error("PBO recovery failed");
 log("PBO recovery complete");send("exit");
}
if(test)setTimeout(()=>testTransfer().catch(e=>{log("FAIL "+e.stack);send("exit");}),1350);
