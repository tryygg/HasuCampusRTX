const wait=ms=>new Promise(r=>setTimeout(r,ms));
const verify={started:false,go:false,original(){},frame(){
 if(this.go){pn=this.initial+.26*Math.sin((performance.now()-this.startedAt)*.00154);me=true;}
}};
async function runRate(){
 const start=performance.now();
 while(!co.show||!Ve||document.getElementById("loading")||!shown||maxMode!==3){
  if(performance.now()-start>70000)throw Error("no DLSS surface");
  await wait(100);
 }
 verify.started=true;
 co.show("night");hR("stage");
 campusWeather.choose("cycle",false);campusWeather.choose("season","spring");
 campusWeather.choose("sky","sun");campusWeather.advance(0,true);campusWeather.advance(65);
 await wait(970);verify.initial=pn;
 for(const m of [3,2]){
  setMode(m);await wait(1500);
  verify.startedAt=performance.now();verify.go=true;await wait(700);
  const t=performance.now(),k=shown;
  log("Measure "+m+" begin "+W+"x"+H+" to "+OW+"x"+OH);
  await wait(7200);
  log("Measure "+m+" ACK/s "+(1000*(shown-k)/(performance.now()-t)).toFixed(1));verify.go=false;
  pn=verify.initial;await wait(560);
 }
 send("exit");
}
if(test)setTimeout(()=>runRate().catch(e=>{log("FAIL "+e.stack);send("exit");}),1300);
