// Bound in the original ES module at load time. Keep HUD and input on the original DOM.
const host=window.chrome.webview, send=s=>host.postMessage(s),log=s=>send("log:"+s);
const MB=1024*1024,meshStart=48*MB,outStart=32*MB;
let mem,ui,f32,maxMode=0,mode=0,busy=false,pending=false,version=0,shown=0;
let W,H,OW,OH,seq=0,history="",prevVP,prevActor=[0,0,0,0],last=0;
let sceneRef,depthRef,paintRef,depthPass,packTarget,packQuad,packCamera;
let outside,inside,insideKey="",lamps=[],lightCell="",lightData=new Float32Array(64),lightColors=new Float32Array(64);
let drawing=false,queued=0,misses=0,settle=0,bypass=false,previousEye=null;
const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d',{alpha:false});
canvas.id="campus-dxr-surface";canvas.setAttribute("aria-hidden","true");
canvas.style.display="none";
// Shadow passes borrow the actual meshes. Always roll back in reverse order
// since a single depth material can be shared by multiple objects.
function shadowPass(meshes,scene,renderer,target,camera,near,high){
 const saved=[],background=scene.background,lod=Wt.uLod.value,prior=renderer.getRenderTarget();
 try{
  for(const mesh of meshes){
   const material=mesh.material;
   const depth=material?.userData?.depth;
   const use=depth&&!mesh.userData.noShadow&&!(near&&mesh.userData.far);
   saved.push(mesh,material,mesh.visible,mesh.layers.mask,use?depth:null,depth?.colorWrite);
   mesh.layers.mask=1;
   if(!use){mesh.visible=false;continue;}
   depth.colorWrite=near&&high;mesh.material=depth;
  }
  scene.background=null;Wt.uLod.value=near?0:1;
  renderer.setRenderTarget(target);renderer.clear();renderer.render(scene,camera);
 }finally{
  for(let i=saved.length-6;i>=0;i-=6){
   const mesh=saved[i],depth=saved[i+4];
   if(depth)depth.colorWrite=saved[i+5];
   mesh.material=saved[i+1];mesh.visible=saved[i+2];mesh.layers.mask=saved[i+3];
  }
  scene.background=background;Wt.uLod.value=lod;
  renderer.setRenderTarget(prior);
 }
}
function stageChanged(){
 // Invalidate any outstanding native reply before accepting the next frame.
 version++;history="";seq=0;settle=0;prevVP=null;previousEye=null;
 if(busy)pending=true;
 // es.refresh() invalidated the near shadow cache. Refresh the far map too.
 es.setMood(za);
 me=true;
}
function setMode(which){
 mode=Math.min(maxMode,which);history="";seq=0;shown=0;version++;canvas.style.display="none";
 if(typeof Ve!=="undefined"&&Ve){Ua();me=true;}
 send("mode:"+mode);
}
function size(renderer,width,height,original){
 bypass=!!(tn||_n);
 if(!mode||bypass){renderer.setPixelRatio(original);renderer.setSize(width,height,false);return;}
 const ratio=Math.min(devicePixelRatio,Math.sqrt(3686400/(width*height)),2560/width,1800/height);
 OW=Math.max(8,Math.floor(width*ratio/2)*2);OH=Math.max(8,Math.floor(height*ratio/2)*2);
 W=mode===2?Math.round(OW*2/3):OW;H=mode===2?Math.round(OH*2/3):OH;
 if(renderer.getPixelRatio()!==1)renderer.setPixelRatio(1);
 if(Pi.width!==W||Pi.height!==H){renderer.setSize(W,H,false);history="";version++;}
 if(canvas.width!==OW||canvas.height!==OH){canvas.width=OW;canvas.height=OH;canvas.style.display="none";version++;}
 if(!canvas.isConnected)Pi.after(canvas);
 for(const prop of ["left","top","width","height"])canvas.style[prop]=Pi.style[prop];
 canvas.style.position="fixed";canvas.style.pointerEvents="none";
}
function geometry(scene,room){
 // Static opaque triangles only. Skinned actors and alpha-cutout foliage
 // retain the original shading, so no solid leaf cards enter the BVH.
 const out=new Float32Array(mem,meshStart),bits=new Uint32Array(mem,meshStart);
 let cursor=0,water=0,glass=0;
 scene.updateMatrixWorld(true);
 const visit=o=>{
  if(!o.isMesh||o.isSkinnedMesh||o.isInstancedMesh||o.userData.noShadow)return;
  const g=o.geometry,a=g?.attributes,p=a?.position,m=o.material;
  if(!p||g.isInstancedBufferGeometry||a.skinWeight||!m||m.isSpriteMaterial||a.shade||a.skinIndex)return;
  if(!room&&!m.userData?.depth)return;
  const tag=(m.defines?.KIND===6||/window|glass/.test(o.name))?1:0;
  if(!tag&&(m.transparent||m.alphaTest>0||m.depthWrite===false))return;
  const idx=g.index?.array,n=idx?idx.length:p.count;
  const start=g.drawRange?.start||0,stop=Math.min(n,start+(g.drawRange?.count??Infinity));
  const count=Math.floor((stop-start)/3)*3;
  if(!count||cursor+count*4>out.length)return;
  const e=o.matrixWorld.elements,attr=a.pigment||a.paint||a.color;
  const tint=tag===1?0xcaa887:/trunk|wood/.test(o.name)?0x655f7a:/grass|lawn/.test(o.name)?0x759c89:0xb5bbc6;
  if(tag===1)glass+=count/3;
  let pigment=tint;
  const channel=x=>Math.min(255,Math.floor(255*Math.sqrt(Math.max(0,x))))||0;
  const tone=!room&&a.tone?.itemSize===4?a.tone:null;
  for(let i=start;i<start+count;i++){
   if(tone&&(i-start)%3===0){
    const kind=Math.round(tone.getW(idx?idx[i]:i));
    // Exclude only the liquid triangles. Keep mixed-in rocks and bridges.
    if(kind===11||kind===19){water++;i+=2;continue;}
   }
   let k=idx?idx[i]:i,x=p.getX(k),y=p.getY(k),z=p.getZ(k);
   if(attr?.itemSize>=3&&i%3===start%3)
    pigment=channel(attr.getX(k))|(channel(attr.getY(k))<<8)|(channel(attr.getZ(k))<<16);
   out[cursor++]=x*e[0]+y*e[4]+z*e[8]+e[12];
   out[cursor++]=x*e[1]+y*e[5]+z*e[9]+e[13];
   out[cursor++]=x*e[2]+y*e[6]+z*e[10]+e[14];
   bits[cursor++]=pigment|(tag<<24);
  }
 };
 if(room)scene.traverseVisible(visit);
 else {
  // A single TLAS contains three separately masked sets. Keep unrelated
  // off-camera geometry, and include only the selected set in ray queries.
  const curtain=[],open=[];
  scene.traverse(o=>{
   if(o.name==="live-sceneB")curtain.push(o);
   else if(o.name==="live-sceneC")open.push(o);
   else if(o.name?.startsWith("live-")&&o.material?.alphaToCoverage)return;
   else visit(o);
  });
  ui[227]=cursor/12;curtain.forEach(visit);
  ui[228]=cursor/12;open.forEach(visit);
 }
 ui[224]=cursor/12;
 log("Mesh "+ui[224]+"  glass="+glass+" water="+water);
 return cursor>0;
}
function selectLights(eye){
 if(sceneRef.userData.localLighting){lightCell="";lightData.fill(0);lightColors.fill(0);return;}
 const cell=[Math.floor(eye.x/6),Math.floor(eye.z/6)].join();
 if(cell===lightCell)return;
 lightCell=cell;lightData.fill(0);lightColors.fill(0);
 const near=lamps.map(l=>[l,(l[0]-eye.x)**2+(l[2]-eye.z)**2]).sort((a,b)=>a[1]-b[1]);
 near.slice(0,16).forEach(([[x,y,z,r,c,power]],i)=>{
  const rgb=new Ot(c);
  lightData.set([x,y+.72,z,Math.min(3.3,Math.max(.4,power*1.6))],4*i);
  lightColors.set([rgb.r,rgb.g,rgb.b,r],i*4);
 });
}
function packDepth(){
 if(!depthPass){
  const shader=Ar("uniform highp sampler2D rawDepth,paint;uniform bool exterior;void main(){ivec2 p=ivec2(gl_FragCoord.xy);highp uint z=uint(round(texelFetch(rawDepth,p,0).r*16777215.));float a=exterior?round(255.*texelFetch(paint,p,0).a):255.;o=vec4(float(z&255u),float((z>>8)&255u),float((z>>16)&255u),a)/255.;}",{rawDepth:se(null),paint:se(null),exterior:se(false)});
  depthPass=new $n();packCamera=new Uo();packQuad=new Ft(new bn(2,2),shader);packQuad.frustumCulled=false;
  depthPass.add(packQuad);packTarget=new un(W,H,{depthBuffer:false});
 }
 if(packTarget.width!==W||packTarget.height!==H)packTarget.setSize(W,H);
 packQuad.material.uniforms.rawDepth.value=depthRef;
 packQuad.material.uniforms.paint.value=paintRef||depthRef;
 packQuad.material.uniforms.exterior.value=!!paintRef;
 Ve.setRenderTarget(packTarget);
 try{
  Ve.render(depthPass,packCamera);
  Ve.readRenderTargetPixels(packTarget,0,0,W,H,new Uint8Array(mem,4096+W*H*4,W*H*4));
 }finally{Ve.setRenderTarget(null);}
}
function radical(i,base){
 let sum=0,p=1;
 while(i>0){p/=base;sum+=p*(i%base);i=Math.floor(i/base);}
 return sum;
}
function capture(vp,jx,jy){
 if(!depthRef||!sceneRef||depthRef.image.width!==W||depthRef.image.height!==H){
  if(misses++<4)log("No depth "+depthRef?.image?.width+" "+W+" "+Pd());
  canvas.style.display="none";return;
 }
 const room=!!kt,stage=room?0:(co.state?.()??0);
 const id=room?Pd():Pd()+",live="+stage,time=performance.now(),eye=oe.position;
 const gl=Ve.getContext();
 gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(mem,4096,W*H*4));
 packDepth();
 let build=room?(inside!==sceneRef||insideKey!==id):outside!==sceneRef;
 if(build){
  if(!geometry(sceneRef,room)){canvas.style.display="none";return;}
  if(room){inside=sceneRef;insideKey=id;}else outside=sceneRef;
 }
 const cut=history!==id||build||time-last>500||!prevVP||previousEye?.distanceTo(eye)>3;
 if(cut||!prevVP.equals(vp))settle=mode===3?8:18;
 previousEye=eye.clone();
 const actor=povCurrent&&viewMode===3?[_t.x,_t.y+.85,_t.z,.96]:[0,0,0,0];
 const mask=stage===1?3:stage===2?5:1;
 ui.set([W,H,OW,OH,seq,cut?1:0,mask,mode>=2?1:0]);ui[225]=+room;ui[226]=+build;
 f32.set([eye.x,eye.y,eye.z,1],8);
 const sun=Wt.uSunDir.value;
 f32.set([sun.x,sun.y,sun.z,0],12);
 f32.set([Wt.uDawn.value,Wt.uDusk.value,+ (Wt.uNight.value>.8),+room],16);
 f32.set([jx,jy,Math.min(100,Math.max(1,time-last)),Wt.uTime.value],20);
 f32.set(vp.clone().invert().elements,24);f32.set(vp.elements,40);f32.set((cut?vp:prevVP).elements,56);
 selectLights(eye);f32.set(lightData,72);f32.set(actor,136);f32.set(cut?actor:prevActor,140);f32.set(lightColors,144);
 if(cut&&test)log("Frame "+id+" eye="+eye.toArray()+" mood="+Array.from(f32.slice(16,20))+" lamp="+Array.from(lightData.slice(0,4)));
 history=id;prevVP=vp;prevActor=actor;last=time;
 queued=version;busy=true;seq++;send("frame");
}
function draw(render){
 if(bypass!==!!(tn||_n))Ua();
 if(test&&verify.started)Wt.uTime.value=17.5;
 if(!mode||!mem||_n||tn||ro||!W){
  canvas.style.display="none";history="";if(busy)version++;
  render();if(test)verify.original();return;
 }
 if(busy){pending=true;return;}
 depthRef=sceneRef=paintRef=null;drawing=true;
 oe.updateMatrixWorld(true);
 const original=oe.projectionMatrix.clone(),vp=new Nt().multiplyMatrices(original,oe.matrixWorldInverse);
 const period=mode===3?8:18;
 const jx=mode>=2?radical(seq%period+1,2)-.5:0,jy=mode>=2?radical(seq%period+1,3)-.5:0;
 oe.projectionMatrix.elements[8]+=jx*2/W;oe.projectionMatrix.elements[9]-=jy*2/H;
 oe.projectionMatrixInverse.copy(oe.projectionMatrix).invert();
 try{render();}
 finally{drawing=false;oe.projectionMatrix.copy(original);oe.projectionMatrixInverse.copy(original).invert();}
 try{capture(vp,jx,jy);}catch(e){log(e.stack);maxMode=0;setMode(0);}
}
host.addEventListener("sharedbufferreceived",event=>{
 mem=event.getBuffer();ui=new Uint32Array(mem,0,1024);f32=new Float32Array(mem,0,1024);
 maxMode=Number(event.additionalData);log("Bridge "+mem.byteLength+" modes "+maxMode);
 setMode(maxMode);
});
host.addEventListener("message",e=>{
 if(test&&e.data==="captured"){send("exit");return;}
 if(e.data==="done"){
  busy=false;
  if(queued===version&&mode){
   ctx.putImageData(new ImageData(new Uint8ClampedArray(mem,outStart,OW*OH*4),OW,OH),0,0);
   canvas.style.display="block";shown++;
   if(test)verify.frame();
  }
  if(pending||(mode>=2&&settle-->0)||(!kt&&mode&&!bypass&&ui[231]>0)||test)me=true;
  pending=false;
 }else if(e.data==="native"||e.data==="off"){
  busy=false;maxMode=e.data==="native"?1:0;setMode(maxMode);
 }
});
addEventListener("keydown",e=>{
 if(e.code==="F6"||e.code==="F7"||e.code==="F11"){
  e.preventDefault();e.stopImmediatePropagation();
  if(!e.repeat){
   if(e.code==="F6")setMode((mode+1)%(maxMode+1));
   else if(e.code==="F7")setMode(mode===2?3:2);
   else send("fullscreen");
  }
 }
},true);
// Test-only camera sequence, disabled in user sessions.
const verify={
 started:false,index:0,step:0,t0:0,
 spots:[["stage","night"],["avenue","day"],["garden","dusk"],["classroom","day"]],
 save(surface,suffix){
  const label=this.spots[this.index].join("-")+"-"+suffix;
  send("snap:"+label+","+surface.toDataURL("image/png").split(",")[1]);
 },
 start(){
  if(!co.show||!Ve||document.getElementById("loading")||busy){setTimeout(()=>this.start(),200);return;}
  if(this.index===this.spots.length){
   co.show("night");hR("stage");this.step=5;
   dispatchEvent(new KeyboardEvent("keydown",{code:"F7"}));
   if(mode!==2)log("FAIL F7");
   this.startYaw=pn;return;
  }
  this.step=0;this.started=true;const [spot,mood]=this.spots[this.index];
  setMode(0);co.show(mood);hR(spot);log("Visiting "+spot+" "+mood);
  const wait=()=>{
   if(spot==="classroom"&&!kt){setTimeout(wait,150);return;}
   this.step=1;me=true;
  };
  setTimeout(wait,1300);
 },
 original(){
  if(this.step!==1||mode)return;
  this.save(Pi,"original");this.step=2;
  setTimeout(()=>setMode(1),80);
 },
 frame(){
  if(this.step===5){
   if(shown===10)this.t0=performance.now();
   pn=this.startYaw+Math.sin(Math.max(0,shown-10)*Math.PI/36)*.235;
   if(shown===42)send("snap:motion-quality,"+canvas.toDataURL("image/png").split(",")[1]);
   if(shown===82){
    log("Stage pan, 72 DLSS frames, mean="+((performance.now()-this.t0)/72).toFixed(1)+"ms");
    this.step=6;dispatchEvent(new KeyboardEvent("keydown",{code:"F6"}));
    if(mode!==3)log("FAIL F6");
   }
   return;
  }
  if(this.step===6){
   if(shown===18){
    const rect=canvas.getBoundingClientRect();
    log("Surface "+rect.width+" x "+rect.height+", pointer="+getComputedStyle(canvas).pointerEvents);
    send("preview");setTimeout(()=>{log("Preview timeout");send("exit");},7000);
   }
   return;
  }
  if(this.step===2&&mode===1&&shown>=3){
   this.save(canvas,"dxr");this.step=3;setMode(2);
  }else if(this.step>=3&&shown===4)this.t0=performance.now();
  else if(this.step>=3&&shown===22){
   const type=mode===2?"quality":"dlaa";
   log("Test "+type+" mean frame time="+((performance.now()-this.t0)/18).toFixed(1)+"ms");
   this.save(canvas,type);
   if(this.step===3){this.step=4;setMode(3);}
   else {this.step=0;this.index++;setTimeout(()=>this.start(),100);}
  }
 }
};
if(test){
 setTimeout(()=>verify.start(),1500);
 setInterval(()=>{if(!co.show)log("Loading "+document.getElementById("loading")?.innerText?.slice(0,160));},8000);
}
send("ready");
return {draw,size,shadowPass,stageChanged,record(scene,depth,paint){if(drawing){sceneRef=scene;depthRef=depth;paintRef=paint;}},
 lamps(list){lamps=Array.from(list);lightCell="";log("Source lamps "+lamps.length);}};

