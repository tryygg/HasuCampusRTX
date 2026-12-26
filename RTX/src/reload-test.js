const pause=ms=>new Promise(r=>setTimeout(r,ms));
const demand=(q,m)=>{if(!q)throw Error(m);};
const until=async (f,windowMs=125000)=>{
 const t=performance.now();while(!f()){if(performance.now()-t>windowMs)throw Error("wait expired "+Pd()+" mode "+mode);await pause(31);}
};
const verify={started:false,frame(){},original(){}};
async function suite(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>3);
 if(!sessionStorage.getItem("reloaded")){
  sessionStorage.setItem("reloaded","yes");
  co.show("night");hR("stage");
  await until(()=>busy);log("reload while busy");location.reload();return;
 }
 sessionStorage.removeItem("reloaded");
 verify.started=true;log("reload finished "+mode+" "+mem.byteLength);
 campusWeather.choose("cycle",false);
 campusWeather.choose("sky","snow");campusWeather.choose("season","winter");campusWeather.advance(0,true);campusWeather.advance(86);
 for(let i=0;i<20;i++){setMode(i%4);await pause(26);}
 setMode(3);await until(()=>shown>6);
 co.show("day");hR("classroom");await until(()=>!!kt&&!!inside&&shown>9);
 await pause(160);log("CLASS "+Array.from(f32.slice(208,219)));demand(f32.slice(208,219).every(x=>x===0),"leak in closed room");
 hR("stage");await until(()=>!kt&&!ui[225]&&shown>12);
 for(const name of ["omicho","utatsu","station","aquarium","kenrokuen","campus"]){
  await tripGo(name);
  if(name==="campus"){await until(()=>!kanazawa);break;}
  demand(!!kanazawa,"missing "+name);
  const day=["omicho","aquarium"].includes(name);
  kanazawa.changeTime(day?"day":"night");setMode(3);
  await until(()=>shown>8);
  log("LIGHTS "+name+" selected="+ui[229]+" source="+kanazawa.scene.userData.lightRig.count+" local="+ui[230]+" scene="+f32[15]+" mix="+Array.from(f32.slice(16,20))+" "+direct);
  demand(ui[230]===1&&ui[229]>0,"light data "+name);
 }
 co.show("night");hR("stage");setMode(2);
 await until(()=>shown>8);demand(!ui[230]&&ui[229],"campus lighting failed");
 log("roundtrip complete");send("exit");
}
if(test)setTimeout(()=>suite().catch(e=>{log("FAIL "+e.stack);send("exit");}),1500);
