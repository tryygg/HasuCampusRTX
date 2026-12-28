// Interleaved native presentations. All blocks use the same camera,
// simulation interval, DLAA jitter period, lighting and precipitation.
const rasterTimings=false;
const cases=[
 ["utatsu","bench","dusk","summer","sun"],["utatsu","rail","night","winter","sun"],
 ["station","gate","night","summer","rain"],["kenrokuen","oldpine","day","winter","snow"],
 ["higashi","avenue","night","spring","rain"],["omicho","seafood","day","summer","sun"],
 ["omicho","pot","day","summer","sun"],["masuho","shore","dusk","summer","sun"]
];
// The gate is useful as a control but the fountain is outside its frame.
// Also stress the pixels actually touched by the four local effects.
if(rasterTimings)cases.push(
 ["masuho","tide","dusk","summer","sun",[-70.845,-31.287,1.049,-.183,-14.04,47]],
 ["omicho","trays","day","summer","sun",[1.065,10.51,-1.045,-.347,0,45]],
 ["higashi","lattice","night","autumn","rain",[-1.22,39.186,.327,.026,0,54]],
 ["station","clock","night","summer","rain",[.27,36.35,3.094,-.301,1.347,40]]
);
const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
const until=async f=>{
 const t=performance.now();
 while(!f()){if(performance.now()-t>130000)throw Error("Ambience timed out "+f);await wait(24);}
};
// Optional, test-only GL timer. Read availability on subsequent draws so
// measuring the scene doesn't turn the frame loop into a synchronous wait.
function rasterTimer(gl){
 const ext=gl.getExtension("EXT_disjoint_timer_query_webgl2");
 if(!ext)throw Error("WebGL elapsed queries unavailable");
 const pending=[];
 function collect(){
  if(gl.getParameter(ext.GPU_DISJOINT_EXT))throw Error("WebGL clock disjoint");
  while(pending.length){
   const {query,out}=pending[0];
   if(!gl.getQueryParameter(query,gl.QUERY_RESULT_AVAILABLE))return false;
   out.push(gl.getQueryParameter(query,gl.QUERY_RESULT)*1e-6);
   gl.deleteQuery(query);pending.shift();
  }
  return true;
 }
 return {collect,start(out){
  const query=gl.createQuery();
  gl.beginQuery(ext.TIME_ELAPSED_EXT,query);
  // The synchronous draw and its frame submission finish before this runs.
  queueMicrotask(()=>{
   gl.endQuery(ext.TIME_ELAPSED_EXT);pending.push({query,out});
  });
 }};
}
let timer;
const verify={
 beforeFrame(index){
  if(this.pose)Rd(this.pose);
  if(!timer||!this.report||this.timerError)return;
  try{
   timer.collect();
   if(index>=24&&index<136)timer.start(this.raster);
  }catch(error){this.timerError=error;}
 },
 started:false,original(){},step:0,
 syncWeather(){
  if(!this.started)return;
  const u=campusWeather.uniforms;
  u.wxLand.value[3]=13.25+this.step/60;
  u.wxWind.value.set([.71,.64,.956,13]);
 },
 frame(){
  if(!this.report)return;
  const now=performance.now();
  if(this.step>=24){
   this.samples.push(now-this.previous);
   if(f32[276]>0)this.timings.push(f32[276]+f32[277]+f32[278]+f32[279]);
  }
  this.previous=now;
  this.step++;
  if(this.samples.length===112){
   const done=this.report;this.report=null;done({times:this.samples,gpu:this.timings,web:this.raster});
  }
 }
};
function block(life){
 globalThis.__hasuLife=life;
 setMode(3);verify.step=0;verify.samples=[];verify.timings=[];verify.raster=[];me=true;
 return new Promise(done=>{verify.report=done;});
}
function measure(seq){
 const x=seq.slice().sort((a,b)=>a-b);
 const cut=Math.floor(x.length*.06),mid=x.slice(cut,-cut);
 return {mean:x.reduce((a,b)=>a+b)/x.length,trim:mid.reduce((a,b)=>a+b)/mid.length,
   median:x[x.length>>1],p95:x[Math.floor(.95*x.length)]};
}
async function exercise(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode===3&&shown>5&&direct);
 if(rasterTimings)timer=rasterTimer(Ve.getContext());
 verify.started=true;campusWeather.choose("cycle",false);
 for(const [id,shot,time,season,sky,pose] of cases){
  verify.pose=null;
  await tripGo(id,pose?undefined:shot);
  if(!kanazawa||(kanazawa.id??"utatsu")!==id)throw Error("Scene "+id);
  if(pose){
   verify.pose=pose;Rd(pose);
   oe.fov=tripZoom=pose[5];oe.updateProjectionMatrix();
  }
  kanazawa.changeTime(time);campusWeather.choose("season",season);campusWeather.choose("sky",sky);
  campusWeather.choose("strength",.81);campusWeather.advance(0,true);campusWeather.advance(65);
  setMode(3);await until(()=>shown>24&&outside===kanazawa.scene);
  const seq=[[],[]],native=[[],[]],raster=[[],[]],samples=[];
  const order=[false,true,true,false];
  if(timer)order.push(true,false,false,true);
  for(const on of order){
   const {times,gpu,web}=await block(on);
   if(timer){
    if(verify.timerError)throw verify.timerError;
    await until(timer.collect);
    if(web.length!==112||!web.every(x=>Number.isFinite(x)&&x>0))throw Error("Incomplete WebGL timings");
    raster[Number(on)].push(...web);
   }
   seq[Number(on)].push(...times);native[Number(on)].push(...gpu);samples.push(+measure(times).trim.toFixed(3));
  }
  if(!direct||mode!==3)throw Error("lost native output");
  const off=measure(seq[0]),on=measure(seq[1]);
  const stats={scene:id+"-"+shot,off,on,blocks:samples,change:100*(on.trim/off.trim-1),
   nativeMs:native.map(xs=>xs.length>=20?measure(xs).trim:null)};
  if(timer)stats.webglMs=raster.map(measure);
  log("AMBIENCE "+JSON.stringify(stats,(key,v)=>typeof v==="number"?+v.toFixed(3):v));
 }
 delete globalThis.__hasuLife;log("Ambience complete");send("exit");
}
if(test)setTimeout(async()=>{
 const Clock=Date;
 // Use the same fountain glyphs in each measured block. Leave Date.now,
 // performance.now and the GPU clock untouched for real elapsed times.
 if(rasterTimings)globalThis.Date=class extends Clock{
  constructor(...args){super(...(args.length?args:[2026,11,28,17,46,2]));}
 };
 try{await exercise();}
 catch(e){log("FAIL "+e.stack);send("exit");}
 finally{globalThis.Date=Clock;delete globalThis.__hasuLife;}
},1000);
