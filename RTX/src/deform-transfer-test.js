// Direct-presentation regression. Force lossless two-plane validation and
// compare the actual texture and buffer kernels during visible deformation.
const verify={
 started:false,textureTest:false,reset:false,original(){},
 beforeFrame(i){
  if(!this.reset)return;
  this.reset=false;this.textureTest=true;texture.reset();
 },
 frame(){
  if(this.textureTest&&ui[258]){
   log((this.wind?"Validated wind frame ":"Validated object frame ")+ui[4]+" history="+ui[261]);
   this.textureTest=false;
  }
 }
};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function until(fn,time=35000){
 const start=performance.now();
 while(!fn()){if(performance.now()-start>time)throw Error("Timeout "+fn+" "+Pd());await wait(35);}
}
async function exercise(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&shown>5,110000);
 if(maxMode<3||!direct)throw Error("Require NGX and direct presentation");
 verify.started=true;campusWeather.choose("cycle",false);
 campusWeather.choose("season","spring");campusWeather.choose("sky","sun");campusWeather.advance(0,true);
 co.show("day");hR("gate");
 for(const [id,key] of [["aquarium","whale"],["tedori","horse"]]){
  await tripGo(id,key);
  await until(()=>shown>4&&outside===kanazawa.scene&&ui[261]);
  for(const m of [3,2]){
   setMode(m);await until(()=>shown>=10&&mode===m&&ui[261]&&ui[7]);
   if(texture.active){verify.reset=true;await until(()=>!verify.reset&&!verify.textureTest);}
   const tick=performance.now(),mark=shown;
   await until(()=>shown>=mark+80);
   log("Object DXGI "+key+" mode="+m+" input="+W+"x"+H+" texture="+texture.active+
    " frames="+(shown-mark)+" fps="+(1000*(shown-mark)/(performance.now()-tick)).toFixed(1));
   if(!direct||!ui[261]||!ui[260])throw Error("lost history or direct presentation");
  }
 }
 await tripGo("higashi","avenue");
 verify.wind=true;
 for(const m of [3,2]){
  setMode(m);
  await until(()=>shown>=10&&mode===m&&f32[267]===1&&ui[7]);
  if(!direct||!texture.active||ui[260]||ui[261])throw Error("Unexpected wind path");
  verify.reset=true;
  await until(()=>!verify.reset&&!verify.textureTest);
 }
 await tripGo("campus");
 await until(()=>!kanazawa&&!ui[260]&&!ui[230]&&!f32[267]&&shown>3);
 log("Object transfer complete");send("exit");
}
if(test)setTimeout(()=>exercise().catch(e=>{log("FAIL "+e.stack);send("exit");}),900);
