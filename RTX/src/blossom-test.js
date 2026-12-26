// Loaded only in an isolated --test harness in place of the normal screenshot tour.
const verify={
 started:false,frame(){},original(){},
 async start(){
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  const until=async f=>{
   const start=performance.now();
   while(!f()){if(performance.now()-start>100000)throw Error("Timeout before "+String(f));await sleep(20);}
  };
  const sample=(label,source=canvas)=>send("snap:"+label+","+source.toDataURL("image/png").split(",")[1]);
  await until(()=>co.show&&Ve&&!document.getElementById('loading')&&shown>4);
  this.started=true;
  co.show("day");hR("stage");await sleep(560);
  const before=campusWeather.state();campusWeather.choose("cycle",false);
  setMode(3);
  const o=ye.getObjectByName("stage-blossom"),p=o.geometry.getAttribute("place");
  const signature=()=>[o.visible,o.geometry.instanceCount,p.count,p.version,o.material.uuid,co.state()].join("|");
  const initial=signature();
  // O6 renames each user fragment to shade_ and appends a shared main().
  const source=o.material.fragmentShader;
  const body=source.slice(source.lastIndexOf("void shade_"));
  if(/wxLand|wxLeaf|wxSeason/.test(body)||!body.includes("mix(live,day,D)"))throw Error("Stage prop uses a seasonal leaf material");
  if(!o.visible||!p.count)throw Error("Stage prop missing");
  for(const season of ["spring","summer","autumn","winter"]){
   campusWeather.choose("sky","sun");campusWeather.choose("season",season);
   campusWeather.advance(0,true);campusWeather.advance(125);me=true;
   let current=shown;await until(()=>shown>=current+17);
   sample("fixed-"+season);await sleep(86);
   if(signature()!==initial)throw Error("Decoration changed in "+season);
   log("Fixed decoration "+season+" count="+p.count+" leaf fall="+campusWeather.uniforms.wxLand.value[2]);
  }
  for(const k of ["season","sky","cycle","strength"])campusWeather.choose(k,before[k]);campusWeather.advance(0,true);
  log("Fixed prop test");send("exit");
 }
};
if(test)setTimeout(()=>verify.start().catch(e=>{log("FAIL "+e.stack);send("exit");}),1000);
