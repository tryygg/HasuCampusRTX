// Render each test twice against identical colour, geometry and depth.
// Only one group of constant-buffer entries changes on the second dispatch.
const require=(value,why)=>{if(!value)throw Error(why);};
const cases=[
 ["stage","day","winter","snow","weather"],
 ["pier","day","summer","rain","weather"],
 ["stage","night","summer","sun","lights"],
 ["station","night","winter","snow","lights","gate"],
 ["saigawa","night","summer","sun","lights","deck"],
 ["omicho","day","summer","sun","lights","oden"],
 ["kenrokuen","day","winter","snow","weather","lantern"]
];
function stop(e){log("FAIL "+String(e.stack||e));send("exit");}
const verify={
 started:false,original(){},n:0,count:0,pass:0,active:false,
 again(){ui[226]=0;ui[5]=1;busy=true;send("frame");},
 frame(){
  if(!this.active||mode!==1)return;
  try{
   const [id,time,season,sky,group]=cases[this.n];
   const src=new Uint8Array(mem,4096,W*H*4),dst=new Uint8Array(mem,outStart,OW*OH*4);
   if(!this.pass){
    if(++this.count<10)return;
    require(!direct&&W===OW&&H===OH,"use WebGL presentation and native DXR");
    require(f32[season==="winter"?211:209]>.95,"season weights "+id);
    if(sky==="snow")require(f32[215]>.3&&f32[216]>.02,"snow state");
    if(sky==="rain")require(f32[214]>.3&&f32[217]>.02,"rain state");
    this.originalLight=dst.slice();
    this.pass=1;ui[235]=2;this.again();return;
   }
   if(this.pass===1){
    let max=0,changed=0;
    for(let j=0;j<H;j++)for(let k=0;k<4*W;k++){
     if((k&3)===3)continue;
     const d=Math.abs(dst[j*4*W+k]-src[(H-1-j)*4*W+k]);
     if(d)changed++;
     max=Math.max(max,d);
    }
    log("Linear roundtrip "+id+" max="+max+" changed="+changed+" channels="+W*H*3);
    require(max<=1,"incorrect transfer function "+id);
    ui[235]=0;this.pass=2;
    if(group==="lights"){require(ui[229]>0,"no lamp "+id);ui[229]=0;}
    else f32.fill(0,208,219);
    this.again();return;
   }
   let percent=0,worst=0,delta=0;
   for(let p=0;p<dst.length;p+=4){
    const rgb=this.originalLight;
    const d=Math.max(Math.abs(rgb[p]-dst[p]),Math.abs(rgb[p+1]-dst[p+1]),Math.abs(rgb[p+2]-dst[p+2]));
    if(d>0)percent++;
    worst=Math.max(worst,d);delta+=d;
   }
   log("Contribution "+group+" "+id+" changed="+percent+" peak="+worst+" mean="+(delta/(W*H)).toFixed(4));
   require(percent>16&&worst>=1,"no receiver changes "+id+" "+group);
   this.active=false;this.n++;this.originalLight=null;this.pass=this.count=0;invalidate();
   setTimeout(()=>next().catch(stop),60);
  }catch(e){this.active=false;stop(e);}
 }
};
async function next(){
 if(!co.show||!Ve||document.getElementById("loading")||!shown){setTimeout(()=>next().catch(stop),210);return;}
 if(verify.n>=cases.length){log("Transport tests complete");send("exit");return;}
 const [id,time,season,sky,group,key]=cases[verify.n];
 verify.started=true;
 campusWeather.choose("cycle",false);campusWeather.choose("season",season);
 campusWeather.choose("sky",sky);campusWeather.choose("strength",.89);
 campusWeather.advance(0,true);campusWeather.advance(65);
 if(id==="stage"||id==="pier"){
  co.show(time);hR(id);
  if(id==="pier"){pn=-.85;yi=-.33;}
 }else{
  await tripGo(id,key);require(kanazawa?.id===id,"load "+id);
  kanazawa.changeTime(time);
 }
 setMode(1);verify.active=true;me=true;
}
if(test)setTimeout(()=>next().catch(stop),1000);
