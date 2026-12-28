// Validate the actual R16G16 vectors. The debug view encodes eight steps per pixel.
function checkActorSamples(){
 // Synthetic deformation isolates the header and old-pose lifetime from
 // game input. It never creates or replaces a visible character.
 const matrixWorld=new Nt(),base=new Float32Array([
  -.12,.09,.02, -.12,.31,.01, .12,.08,0, .17,.76,.1, .21,.93,.04, .12,1.15,.03
 ]);
 const part={base,p:{array:base.slice()},mesh:{visible:true,matrixWorld}};
 const player={height:1.5,skin:[part],head:[{visible:true,matrixWorld}],dir:.1};
 const a=new Float32Array(1024),b=new Float32Array(1024);
 const require=(value,msg)=>{if(!value)throw Error("Actor "+msg);};
 try{
  capturePlayer(a,player,true);
  const n=a[143];
  require(n>=5&&n<=20,"sample count");
  for(let j=0;j<n*4;j++)require(a[320+j]===a[400+j],"first frame");
  part.p.array[2]+=.11;
  matrixWorld.elements[12]=.26;player.dir+=.22;
  capturePlayer(b,player,false);
  let foot=false;
  for(let j=0;j<n*4;j+=4){
   require(b[400+j]===a[320+j]&&b[402+j]===a[322+j],"skipped previous pose");
   require(Math.abs(b[320+j]-b[400+j]-.26)<1e-5,"root transform");
   if(Math.abs(b[322+j]-b[402+j]-.11)<1e-5)foot=true;
  }
  require(foot&&Math.abs(b[141]-Math.sin(-.22))<1e-5,"foot or yaw");
  capturePlayer(b,player,true);
  for(let j=0;j<n*4;j++)require(b[320+j]===b[400+j],"pose cut");
  const shirt={...part,p:{array:base.slice()}};
  player.skin=[shirt];
  capturePlayer(b,player,false);
  require(playerSamples.skin===player.skin,"outfit");
  for(let j=0;j<n*4;j++)require(b[320+j]===b[400+j],"outfit cut");
  player.standing=true;player.model={matrixWorld};player.drop=.02;
  capturePlayer(b,player,false);
  require(Math.abs(b[136]-.26)<1e-5&&Math.abs(b[137]+.02)<1e-5,"stand-in space");
  log("Actor MV samples="+n+" transform, foot, yaw, cut, outfit, stand-in OK");
 }finally{capturePlayer(b,null,true);}
}
// Solve a 3x3 system using ONLY the two ordinary view-projection matrices.
// This double-precision reference never reads the shader's sky transform.
function skyTransform(){
 const row=(base,r)=>[0,4,8].map(c=>f32[base+c+r]);
 const cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a];
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
 const x=row(40,0),y=row(40,1),w=row(40,3);
 const u=cross(y,w),v=cross(w,x),n=cross(x,y);
 // The inverse determinant cancels when dividing by clip w.
 return [0,1,3].map(r=>{
  const axis=row(56,r);
  return [dot(axis,u),dot(axis,v),dot(axis,n)];
 });
}
const verify={
 started:false,motionVectors:false,original(){},
 beforeFrame(i){
  if(!this.motionVectors)return;
  if(!this.fov)this.fov=oe.fov;
  const x=Math.min(.84,Math.max(0,i-12)*.049)+(i>=63?4.3:0);
  const yaw=Math.min(12,Math.max(0,i-33))*.0042;
  Rd([-58.5+x,106.6,2.03+yaw,.43,-6.31-eo()]);
  oe.fov=this.fov-Math.min(12,Math.max(0,i-48))*.18;
  oe.updateProjectionMatrix();
 },
 frame(){
  if(!this.motionVectors||mode!==1)return;
  const k=ui[4];if(k<5)return;
  const pixels=new Uint8Array(mem,outStart,OW*OH*4);
  const movement=k===63?"cut":k>49&&k<61?"zoom":k>35&&k<46?"pan":k>14&&k<30?"translate":k<11?"idle":"";
  if(!movement)return;
  const [a,b,c]=skyTransform(),limit=t=>Math.min(15.875,Math.max(-16,t));
  let stars=0,sky=0,worst=0,error=0,near=0,ground=0;
  for(let j=0;j<OW*OH*4;j+=4*29){
   const dx=(pixels[j]-128)/8,dy=(pixels[j+1]-128)/8,amount=Math.hypot(dx,dy);
   if(pixels[j+2]>245){
    sky+=amount;stars++;worst=Math.max(worst,amount);
    const index=j/4,x=((index%OW)+.5)*2/OW-1,y=1-(Math.floor(index/OW)+.5)*2/OH;
    const den=c[0]*x+c[1]*y+c[2];
    const expectedX=((a[0]*x+a[1]*y+a[2])/den-x)*OW*.5;
    const expectedY=(y-(b[0]*x+b[1]*y+b[2])/den)*OH*.5;
    error=Math.max(error,Math.abs(limit(expectedX)-dx),Math.abs(limit(expectedY)-dy));
   }else{ground++;near+=amount;}
  }
  const dynamic=movement==="pan"||movement==="zoom";
  const ok=stars>140&&ground>100&&error<.15&&Boolean(ui[5])===(movement==="cut")&&
   (dynamic?sky/stars>.7:worst<.18&&(movement==="translate"?near/ground>.1:near/ground<.15));
  if([6,16,26,37,44,51,59,63].includes(k)||!ok)log((ok?"MV ":"FAIL motion vectors ")+
   movement+" frame="+k+" sky="+stars+" average="+(sky/stars).toFixed(3)+
   " max="+worst.toFixed(3)+" scene="+(near/ground).toFixed(3)+" maxAxisError="+error.toFixed(4));
  if(!ok){send("exit");return;}
  if(k===63){log("Motion tests complete");send("exit");}
 }
};
function startMotion(){
 if(!co.show||!Ve||document.getElementById("loading")||!shown){setTimeout(startMotion,160);return;}
 try{checkActorSamples();}catch(e){log("FAIL "+e.stack);send("exit");return;}
 co.show("night");hR("stage");campusWeather.choose("sky","sun");campusWeather.advance(0,true);
 verify.started=true;verify.motionVectors=true;setMode(1);
}
if(test){setTimeout(startMotion,1350);setTimeout(()=>{log("FAIL timeout");send('exit');},150000);}
