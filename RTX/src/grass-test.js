// Appended to spatial-test.js by check-scenes.ps1. Compare the unsorted
// asset against three cell sizes without rebuilding the park or changing LOD.
async function testGrass(){
 const control=[
  [2.72,5.646,.445,-.101,-.32,44],[-.06,4.73,.19,-.114,-.015,43],
  [-4.627,3.38,-.073,-.034,.199,38],[-2.621,1.179,-.194,-.067,.42,33],
  [-1.24,.448,-.561,-.092,1.29,29],[-.405,-.823,-.728,-.095,1.53,27]
 ];
 function pose(f){
  let q=control;
  const t=f+.4*(f*f*(3-2*f)-f);
  while(q.length>1)q=q.slice(0,-1).map((v,i)=>v.map((x,j)=>x+t*(q[i+1][j]-x)));
  return q[0];
 }
 function show(p){
  Rd(p);oe.position.y=1.62+p[4];oe.fov=tripZoom=p[5];oe.updateProjectionMatrix();me=true;
 }
 const trail=Array.from({length:211},(_,i)=>pose(Math.floor(841*i/210)/841));
 campusWeather.choose("season","summer");campusWeather.choose("sky","sun");
 campusWeather.advance(0,true);campusWeather.advance(70);
 await tripGo("utatsu","bench");kanazawa.changeTime("dusk");setMode(3);
 await until(()=>shown>9&&outside===kanazawa.scene);
 if(!direct||mode!==3)throw Error("Require DXGI and DLAA");
 const worker=await import(new URL("assets/kanazawa/jobs.js",document.baseURI).href);
 const original=await worker.readAsset(new URL("assets/kanazawa/lookout.bin",document.baseURI).href,"lookout","lookout.bin",false);
 const list=[];
 for(const id of [20,21]){
  const {position,ix}=original.meshes.find(m=>m.id===id);
  const geo=kanazawa.scene.children.find(m=>m.name.startsWith("utatsu-"+id+"-")).geometry;
  if(!geo.userData.runs?.offsets)throw Error("Missing grass grid");
  const variants={0:{ix,runs:undefined}};
  for(const cell of [4,2,1])variants[cell]=worker.grassRuns(position,ix,cell);
  if(!geo.index.array.every((n,i)=>n===variants[2].ix[i]))throw Error("Worker order differs");
  list.push({geo,variants});
 }
 function select(size){
  for(const {geo,variants} of list){
   const part=variants[size];
   geo.index.array.set(part.ix);geo.index.needsUpdate=true;geo.userData.runs=part.runs;
  }
 }
 const views=[pose(0),pose(201/841),pose(470/841),[2,3.5,1.9,-1.11,0,64],
  [-4,1,0,-.98,0,68],[1.6,3.95,1.4,-1.09,-.912,52]];
 for(const size of [4,2,1])for(const p of views){
  show(p);pair(size+"m-"+p,enabled=>select(enabled?size:0));await pause(35);
 }
 const gl=Ve.getContext(),ext=gl.getExtension("EXT_disjoint_timer_query_webgl2");
 const render=Ve.render,timers=[],cpu=[],tris=[];
 Ve.render=function(s,c){
  if(c!==oe||!verify.take||verify.take.i<0)return render.call(this,s,c);
  const query=ext?gl.createQuery():null;
  if(query)gl.beginQuery(ext.TIME_ELAPSED_EXT,query);
  const t0=performance.now();
  const v=render.call(this,s,c);
  cpu.push(performance.now()-t0);
  if(query){gl.endQuery(ext.TIME_ELAPSED_EXT);timers.push(query)}
  tris.push(this.info.render.triangles);
  return v;
 };
 verify.frame=function(){
  if(!this.take||busy||shown===this.last)return;
  this.last=shown;
  const task=this.take,now=performance.now();
  if(task.i>=0)task.samples.push(now-task.t);
  task.t=now;
  if(++task.i>=trail.length){this.take=null;task.done();return}
  show(trail[Math.max(0,task.i)]);
 };
 const avg=xs=>xs.length?+(xs.reduce((a,b)=>a+b,0)/xs.length).toFixed(4):null;
 // Alternate the order to spread out shader warmup and clock drift.
 const orders=[[0,4,2,1],[1,2,4,0],[2,0,1,4],[4,1,0,2]];
 for(const [round,order] of orders.entries())for(const size of order){
  const task={samples:[],i:-20};
  cpu.length=timers.length=tris.length=0;
  select(size);show(trail[0]);
  await new Promise(done=>{task.done=done;verify.take=task});
  await pause(95);
  const gpu=[];
  if(ext&&!gl.getParameter(ext.GPU_DISJOINT_EXT)){
   for(const q of timers)if(gl.getQueryParameter(q,gl.QUERY_RESULT_AVAILABLE))gpu.push(gl.getQueryParameter(q,gl.QUERY_RESULT)/1e6);
  }
  for(const q of timers)gl.deleteQuery(q);
  const samples=task.samples.sort((a,b)=>a-b);
  if(samples.length!==211||!tris.length)throw Error("Missing grass samples");
  log("RESULT "+JSON.stringify({round,size,frames:samples.length,mean:avg(samples),median:samples[105],
    p95:samples[200],p99:samples[208],gpu:avg(gpu),gpuCount:gpu.length,cpu:avg(cpu),tris:Math.round(avg(tris))}));
 }
 Ve.render=render;log("FINISH GRASS");send("exit");
}
