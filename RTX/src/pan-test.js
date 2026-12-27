const wait=ms=>new Promise(r=>setTimeout(r,ms));
const verify={started:false,go:false,original(){},frame(){
 if(this.go){pn=this.initial+.26*Math.sin((performance.now()-this.startedAt)*.00154);me=true;}
}};
async function runRate(){
 const start=performance.now();
 while(!co.show||!Ve||document.getElementById("loading")||!shown||maxMode!==3){
  if(performance.now()-start>123000)throw Error("no DLSS surface");await wait(100);
 }
 verify.started=true;
 co.show("night");hR("stage");
 campusWeather.choose("cycle",false);campusWeather.choose("strength",.90);campusWeather.choose("season","spring");
 campusWeather.choose("sky","sun");campusWeather.advance(0,true);campusWeather.advance(65);
 await wait(970);
 for(const [name,m] of [["stage",3],["quality",2],["lookout",3],["station",3],["park",3]]){
  if(name==="lookout"){await tripGo("utatsu");kanazawa.changeTime("dusk");}
  if(name==="station"){await tripGo("station");kanazawa.changeTime("night");}
  if(name==="park"){await tripGo("kenrokuen","lantern");kanazawa.changeTime("day");campusWeather.choose("season","winter");campusWeather.choose("sky","snow");campusWeather.advance(0,true);campusWeather.advance(65);}
  if(name==="lookout"&&!kanazawa||name==="station"&&kanazawa?.id!=="station"||name==="park"&&kanazawa?.id!=="kenrokuen")throw Error("Camera "+name);
  setMode(m);await wait(1200);
  verify.initial=pn;
  verify.startedAt=performance.now();verify.go=true;await wait(700);
  const t=performance.now(),k=shown;
  log("Measure "+name+" begin "+W+"x"+H+" to "+OW+"x"+OH);
  await wait(6900);
  if(mode!==m||shown<=k||!direct)throw Error("Pan stalled "+name);
  log("Measure "+name+" ACK/s "+(1000*(shown-k)/(performance.now()-t)).toFixed(1));verify.go=false;pn=verify.initial;me=true;
 }
 send("exit");
}
if(test)setTimeout(()=>runRate().catch(e=>{log("FAIL "+e.stack);send("exit");}),1350);
