// Standalone QA sequence. Use the live simulation clock, with no camera input.
const verify={
 started:false,frame(){},original(){},
 async start(){
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  const until=async f=>{
   const start=performance.now();
   while(!f()){if(performance.now()-start>100000)throw Error("Timeout "+String(f));await sleep(25);}
  };
  const save=name=>send("snap:"+name+","+canvas.toDataURL("image/png").split(",")[1]);
  await until(()=>co.show&&Ve&&!document.getElementById("loading")&&shown>4);
  const inspect={};ye.traverse(o=>{
   const g=o.geometry,t=g?.attributes?.tone;
   if(!t||t.itemSize!==4)return;
   const idx=g.index?.array;
   for(let j=0;j<(idx?.length||t.count);j+=3){
    const k=idx?idx[j]:j,kind=Math.round(t.getW(k));
    if(kind===11||kind===19){const id=o.name+" "+kind+" depth="+!!o.material.userData?.depth;inspect[id]=(inspect[id]||0)+1;}
   }
  });log("Water triangles "+JSON.stringify(inspect));
  for(const [id,mood,spot,yaw,pitch,point,quality] of [
   ["pier","day","pier",-.85,-.33],
   ["pier-sunset","dusk","pier",-.85,-.33],
   ["shore","day","shore",-.5,-.2],
   ["garden","day","teahouse",3.14,-.32,[-226,-44.1,-15.12]],
   ["garden-night","night","teahouse",3.14,-.32,[-226,-44.1,-15.12],true],
   ["brook","day","teahouse",.55,-.48,[-170,-47.4],true],
   ["fountain","day","fountain",.41,-.28,[-341.45,248.45,-15.84],true]
  ]){
   if((quality?2:3)!==mode)setMode(quality?2:3);
   co.show(mood);hR(spot);
   if(point)Rd([point[0],point[1],yaw,pitch,point[2]??nd(Ce,point[0],point[1])]);
   if(yaw!==null)pn=yaw;yi=pitch;
   me=true;
   const mark=shown;await until(()=>shown>=mark+24);
   const start=performance.now(),first=shown,t=f32[23],vp=f32.slice(40,56);
   save("water-"+id+"-a");
   await sleep(810);await until(()=>shown>=first+6);
   save("water-"+id+"-b");
   log("Water view "+id+" position="+nR()+" frames="+(shown-first)+" dt="+(performance.now()-start).toFixed(0)+" t="+t.toFixed(3)+" -> "+f32[23].toFixed(3)+" fixed="+vp.every((v,i)=>v===f32[40+i])+" samples="+ui[231]);
  }
  log("Water tests completed");send("exit");
 }
};
if(test)setTimeout(()=>verify.start().catch(e=>{log("FAIL "+e.stack);send("exit");}),900);
