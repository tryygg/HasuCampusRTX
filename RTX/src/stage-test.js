// Loaded only in an isolated --test harness in place of the normal screenshot tour.
const verify={
 started:false,frame(){},original(){
  if(this.needSnapshot){
   send("snap:"+this.needSnapshot+","+Pi.toDataURL("image/png").split(",")[1]);
   this.needSnapshot=null;
  }
 },
 async start(){
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  const until=async f=>{
   const start=performance.now();
   while(!f()){if(performance.now()-start>100000)throw Error("Timeout before "+String(f));await sleep(20);}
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
  co.show("night");hR("live");await sleep(550);
  log("Live test at "+nR()+" action="+E5()+" state="+co.state()+" hr="+hr);
  const details=[];
  ye.traverse(o=>{if(o.name?.startsWith("live-")&&o.isMesh)details.push([o.name,o.visible,o.parent.visible,o.geometry.index?.count,o.geometry.attributes.position.count,o.material.alphaToCoverage,!!o.material.userData?.depth]);});
  log("Stage meshes "+JSON.stringify(details));
  for(const m of [3,2,1]){
   setMode(m);
   await until(()=>shown>=18);
   const prefix="live-"+(["off","dxr","quality","dlaa"][m])+"-";
   if(m===3)sample(prefix+"initial");
   for(let j=0;j<3;j++){
    const current=shown,start=performance.now(),target=key();
    await until(()=>shown>current);
    const first=performance.now();
    if(m===3)sample(prefix+target+"-first");
    await until(()=>shown>=current+(m===2?23:12));
    log("Switch via KeyE mode="+m+" state="+target+" first="+(first-start).toFixed(1)+"ms history="+history+" seq="+seq);
    sample(prefix+target);
   }
  }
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
