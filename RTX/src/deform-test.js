// Runs in --test with WebGL presentation. Verify the real R16G16 motion
// vectors against the previous frame's visible geometry, including glass.
const verify={
 started:false,deformVectors:false,original(){},spot:"",cut:false,
 beforeFrame(i){
  if(this.spot)campusWeather.uniforms.wxLand.value[3]=this.base+i/40+(this.cut?1:0);
 },
 frame(){
  if(!this.deformVectors||!ui[260]||!this.spot||direct)return;
  const n=OW*OH,pixels=new Uint8Array(mem,outStart,n*4),old=this.mask;
  const mask=this.mask=this.spare??new Uint8Array(n);this.spare=old;
  let count=0,moving=0,rest=0,aligned=0,total=0,exposed=0,protectedCount=0,skyMotion=0;
  for(let i=0,x=0;i<n;i++,x=(x+1)%OW){
   const j=i*4,b=pixels[j+2],tracked=b>110,bias=(b&64)!==0;
   mask[i]=+tracked;
   if(!tracked){
    if(old?.[i]&&ui[261]){exposed++;if(bias)protectedCount++;}
    if((b&32)&&(pixels[j]!==128||pixels[j+1]!==128))skyMotion++;
    continue;
   }
   count++;
   const dx=(pixels[j]-128)/8,dy=(pixels[j+1]-128)/8;
   if(dx||dy)moving++;
   if(!old||!ui[261]||Math.max(Math.abs(dx),Math.abs(dy))>=15.8)continue;
   const u=Math.round(x+dx),v=Math.round(Math.floor(i/OW)+dy);
   if(u<0||u>=OW||v<0||v>=OH)continue;
   total++;rest+=old[i];aligned+=old[v*OW+u];
  }
  if(!count)return;
  if(ui[5]){
   log("Cut "+this.spot+" coverage="+count+" moving="+moving);
   this.cutOK=!moving&&!ui[261];return;
  }
  if(!total||!ui[261])return;
  const s=this.sum;
  s.frames++;s.count+=count;s.moving+=moving;s.total+=total;s.aligned+=aligned;s.rest+=rest;
  s.exposed+=exposed;s.protected+=protectedCount;s.skyMotion+=skyMotion;
 }
};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function until(fn,time=35000){
 const start=performance.now();
 while(!fn()){if(performance.now()-start>time)throw Error("Timeout "+fn+" "+Pd());await wait(35);}
}
async function exercise(){
 await until(()=>co.show&&Ve&&!document.getElementById("loading")&&shown>5,110000);
 if(maxMode<3||direct)throw Error("Require NGX and WebGL presentation");
 verify.started=true;campusWeather.choose("cycle",false);
 campusWeather.choose("season","spring");campusWeather.choose("sky","sun");campusWeather.advance(0,true);
 co.show("day");hR("gate");
 for(const [id,key,base] of [["aquarium","whale",2.2],["aquarium","tunnel",1.3],["tedori","horse",4],["tedori","swing",2.4],["karakuri","gear",1.8]]){
  verify.spot="";verify.deformVectors=true;setMode(1);
  await tripGo(id,key);
  if(kanazawa?.id!==id)throw Error(id+" arrival");
  const pose=kanazawa.views?.[key];
  if(!pose)throw Error("Missing pose "+key);
  Rd(pose);
  await until(()=>shown>4&&outside===kanazawa.scene&&ui[260]);
  verify.sum={count:0,moving:0,total:0,aligned:0,rest:0,frames:0,exposed:0,protected:0,skyMotion:0};
  verify.mask=verify.spare=null;verify.base=base;verify.cut=false;verify.spot=key;verify.cutOK=false;
  invalidate();me=true;
  const s=verify.sum;
  await until(()=>s.frames>=7);
  const ratio=(v,t)=>(100*v/Math.max(1,t)).toFixed(2)+"%";
  log("Object MV "+key+" coverage="+Math.round(s.count/s.frames)+" moving="+ratio(s.moving,s.count)+
   " overlap="+ratio(s.rest,s.total)+" -> "+ratio(s.aligned,s.total)+
   " revealed="+s.exposed+" masked="+s.protected+" sky="+s.skyMotion);
  if(s.count<300||s.moving<.5*s.count||s.aligned<.93*s.total||s.aligned<=s.rest||
     s.protected<.99*s.exposed||!s.exposed||s.skyMotion)throw Error("motion "+key+" "+JSON.stringify(s));
  verify.cutOK=false;verify.cut=true;
  await until(()=>verify.cutOK);
  verify.deformVectors=false;
  for(const m of [3,2]){
   setMode(m);await until(()=>shown>=10&&mode===m&&ui[261]&&ui[7]);
   log("Temporal input "+key+" mode="+m+" input="+W+"x"+H);
   if(m===3||key==="horse")send("snap:"+key+"-"+m+","+canvas.toDataURL("image/png").split(",")[1]);
  }
 }
 verify.spot="";await tripGo("campus");
 await until(()=>!kanazawa&&!ui[260]&&!ui[230]&&shown>3);
 log("Object motion complete");send("exit");
}
if(test)setTimeout(()=>exercise().catch(e=>{log("FAIL "+e.stack);send("exit");}),900);
