// Loaded only in an isolated --test harness in place of the normal screenshot tour.
// Inspect the accepted native output, not just the final switch state.
// Use the backdrop where all three sets differ. The original color pass
// has subpixel jitter, so ignore small changes along individual edges.
function backdrop(){
 const data=new Uint8Array(mem,outStart,4*OW*OH);
 const out=[];
 for(let y=Math.floor(OH*.19);y<OH*.40;y+=4)for(let x=Math.floor(OW*.04);x<OW*.26;x+=4){
  const offset=4*(x+y*OW);
  out.push(data[offset],data[offset+1],data[offset+2]);
 }
 return out;
}
function compareSet(previous,first,settled,tag){
 let signal=0,error=0,count=0;
 for(let i=0;i<first.length;i++){
  const diff=Math.abs(previous[i]-settled[i]);
  if(diff<48)continue;
  signal+=diff;error+=Math.abs(first[i]-settled[i]);count++;
 }
 const residual=error/Math.max(1,signal);
 log("Stage first "+tag+" channels="+count+" error="+residual.toFixed(4));
 if(count<Math.max(24,first.length*.03)||residual>.40)throw Error("Old backdrop "+tag);
}
function checkFloor(){
 if(!stageTables)throw Error("Stage terrain worker unavailable");
 const reference=new Int16Array(Ce.length),fast=new Int16Array(Ce.length);
 for(const state of [0,1,2]){
  reference.fill(31425);fast.fill(31425);
  const t=performance.now();n8(reference,state);const mid=performance.now();
  stageFloor(fast,state);const end=performance.now();
  for(let i=0;i<fast.length;i++)if(reference[i]!==fast[i])throw Error("Stage height "+state+" cell "+i);
  log("Stage floor match "+state+" cells="+fast.length+" full="+(mid-t).toFixed(3)+" cached="+(end-mid).toFixed(3));
 }
}
const verify={
 started:false,frame(){
  const current=this.inFlight;
  if(!current||current.first)return;
  current.elapsed=performance.now()-current.start;
  current.first=backdrop();
  current.reset=ui[5];current.mask=ui[6];
  if(mode===3)current.image=canvas.toDataURL("image/png").split(",")[1];
 },original(){
  if(this.needSnapshot){
   send("snap:"+this.needSnapshot+","+Pi.toDataURL("image/png").split(",")[1]);
   this.needSnapshot=null;
  }
 },
 async start(){
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  const until=async (f,timeout=100000)=>{
   const start=performance.now();
   while(!f()){if(performance.now()-start>timeout)throw Error("Timeout before "+String(f));await sleep(20);}
  };
  const sample=(label,source=canvas)=>send("snap:"+label+","+source.toDataURL("image/png").split(",")[1]);
  const key=()=>{
   const before=co.state();
   if(E5()!=="scene")throw Error("Wrong E action "+E5());
   window.dispatchEvent(new KeyboardEvent("keydown",{code:"KeyE",key:"e",bubbles:true,cancelable:true}));
   window.dispatchEvent(new KeyboardEvent("keyup",{code:"KeyE",key:"e",bubbles:true}));
   const after=co.state();
   if(after!==(before+1)%3)throw Error("E did not change set "+before+" "+after);
   return after;
  };
  await until(()=>co.show&&Ve&&!document.getElementById('loading')&&shown>4);
  this.started=true;
  await until(()=>stageTables,8000);
  checkFloor();
  // A wet stage changes the precipitation map. Reading the shelter
  // grid must leave the same camera buffer bound, including with MSAA.
  const effects=campusWeather.effects,read=effects.record;
  let surveys=0;
  effects.record=function(renderer,...args){
   const gl=renderer.getContext(),active=gl.getParameter(gl.DRAW_FRAMEBUFFER_BINDING);
   const result=read.call(this,renderer,...args);
   if(gl.getParameter(gl.DRAW_FRAMEBUFFER_BINDING)!==active)throw Error("Shelter changed the camera buffer");
   surveys++;
   return result;
  };
  campusWeather.choose("cycle",false);
  co.show("night");hR("live");await sleep(550);
  log("Live test at "+nR()+" action="+E5()+" state="+co.state()+" hr="+hr);
  const details=[];
  ye.traverse(o=>{if(o.name?.startsWith("live-")&&o.isMesh)details.push([o.name,o.visible,o.parent.visible,o.geometry.index?.count,o.geometry.attributes.position.count,o.material.alphaToCoverage,!!o.material.userData?.depth]);});
  log("Stage meshes "+JSON.stringify(details));
  for(const m of [3,2,1]){
   const sky=m===3?"rain":m===2?"snow":"sun";
   campusWeather.choose("season",m===2?"winter":"spring");campusWeather.choose("sky",sky);
   campusWeather.choose("strength",.83);campusWeather.advance(0,true);campusWeather.advance(100);
   setMode(m);
   await until(()=>shown>=18);
   const prefix="live-"+(["off","dxr","quality","dlaa"][m])+"-";
   if(m===3)sample(prefix+"initial");
   for(let j=0;j<3;j++){
    const current=shown,previous=backdrop(),prior=surveys;
    const flight=this.inFlight={start:performance.now()};
    const target=key();
    await until(()=>flight.first);
    if(!flight.reset||flight.mask!==[1,3,5][target])throw Error("Stale stage reset or mask");
    if(m===3)send("snap:"+prefix+target+"-first,"+flight.image);
    this.inFlight=null;
    await until(()=>shown>=current+(m===2?23:12));
    if(m>=2&&surveys===prior)throw Error("No shelter read under "+sky);
    if(m===1&&surveys!==prior)throw Error("Dry stage read the shelter grid");
    compareSet(previous,flight.first,backdrop(),prefix+target);
    log("Switch via KeyE mode="+m+" state="+target+" first="+flight.elapsed.toFixed(1)+"ms history="+history+" seq="+seq);
    sample(prefix+target);
   }
  }
  effects.record=read;
  log("Stage shelter checks complete, surveys="+surveys);
  setMode(3);await until(()=>shown>=12);
  for(let i=0;i<8;i++){key();await sleep(14);}
  key();const mark=shown;await until(()=>shown>mark+16);
  log("Rapid KeyE x9 final="+co.state()+" history="+history);
  sample("live-rapid");
  setMode(0);co.show("day");
  for(let j=0;j<3;j++){
   const target=key();
   this.needSnapshot="live-original-day-"+target;me=true;
   await until(()=>!this.needSnapshot);
   log("Switch via KeyE mode=0 state="+target);
  }
  setMode(3);await until(()=>shown>=16);
  sample("live-day-return");
  log("Live tests completed");send("exit");
 }
};
if(test)setTimeout(()=>verify.start().catch(e=>{log("FAIL "+e.stack);send("exit");}),1000);
