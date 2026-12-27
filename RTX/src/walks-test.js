// In-process walk and camera test. Exercise the same tripGo/return path as the atlas.
const verify={started:false,frame(){},original(){}};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const require=(x,msg)=>{if(!x)throw Error(msg);};
const near=(a,b)=>a.length===b.length&&a.every((v,i)=>Math.abs(v-b[i])<.006);
async function until(f){
 const start=performance.now();while(!f()){if(performance.now()-start>(verify.started?43000:125000))throw Error("Timeout "+Pd()+" "+f);await wait(30);}
}
async function checkWalks(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>4);
 verify.started=true;
 campusWeather.choose("cycle",false);
 campusWeather.choose("season","spring");campusWeather.choose("sky","sun");campusWeather.advance(0,true);
 co.show("day");hR("gate");setMode(1);
 await until(()=>shown>4);
 const origin=nR(),before=oe.fov;
 let count=0,views=0;
 for(const [id,place] of Object.entries(tripStops)){
  await tripGo(id);
  const t=kanazawa;
  require(t&&(t.id??"utatsu")===id,"arrival "+id);
  t.changeTime("night");
  require(t.scene.userData.lightRig.count>0,"no local lights "+id);
  const initial=t.pose??[-.4,8.22,0,-.083,0];
  for(const [key,stop] of Object.entries(place.views)){
   const target=stop.pose??t.views?.[key];
   require(target&&target.length===5&&target.every(Number.isFinite),id+" camera "+key);
   const h=t.floor(target[0],target[1],target[4]);
   require(h!=null&&Math.abs(h-target[4])<.091,id+" floor "+key+" "+h+" vs "+target);
   await tripGo(id,key);
   require(kanazawa===t&&near(nR(),target),id+" moved "+key+" "+nR()+" vs "+target);
   require(oe.fov===(stop.fov||t.fov||43),id+" fov "+key);views++;
  }
  await tripGo(id,"");
  require(near(nR(),initial),id+" start");
  const frame=shown;
  await until(()=>outside===t.scene&&ui[230]&&shown>=frame+4);
  if(id==="omicho"){
   const arcade=t.scene;
   for(const [place,shot] of [["maki","grapes"],["hirai","bowl"],["omicho","steps"],["maki","counter"],["hirai","door"],["omicho",""]]){
    await tripGo(place,shot);
    require(kanazawa===t&&t.scene===arcade&&t.id===place,"reloaded market "+place);
    require(near(nR(),shot?t.views[shot]:initial),"wrong shop camera "+place);
    require(tripHere()===place,"wrong location at "+place+" "+shot);
    require(t.roof(_t.x,_t.z,_t.y),"missing shop roof "+place);
    const mark=shown;
    await until(()=>outside===arcade&&ui[230]&&shown>=mark+4);
    require(!ui[226],"rebuilt market geometry "+place);
    require((place==="hirai")===(_t.y>4),"wrong floor at "+place);
   }
   log("Market 6 local jumps, one scene");
  }
  require(ui[229]>0&&ui[229]<=16&&ui[229]<=t.scene.userData.lightRig.count,id+" selection count");
  require(f32[18]>.99,id+" wrong time");
  log("Walk OK "+id+" views="+Object.keys(place.views).length+" lamps="+ui[229]+"/"+t.scene.userData.lightRig.count+" meshes="+Ve.info.memory.geometries+" tex="+Ve.info.memory.textures);
  count++;
 }
 await tripGo("campus");
 require(!kanazawa&&near(origin,nR())&&oe.fov===before,"return pose "+nR());
 const mark=shown;await until(()=>shown>=mark+4&&!ui[230]);
 log("Walks complete "+count+" locations "+views+" views");send("exit");
}
if(test)setTimeout(()=>checkWalks().catch(e=>{log("FAIL "+e.stack);send("exit");}),1000);
