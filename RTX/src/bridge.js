// Bound in the original ES module at load time. Keep HUD and input on the original DOM.
const host=window.chrome.webview, send=s=>host.postMessage(s),log=s=>send("log:"+s);
const MB=1024*1024,meshStart=48*MB,outStart=32*MB;
let mem,ui,f32,maxMode=0,mode=0,busy=false,pending=false,version=0,shown=0;
let W,H,OW,OH,seq=0,history="",prevVP,last=0;
// Mutable scratch stays on this thread. The queued frame owns its header.
const projection=new Nt(),viewProjection=new Nt(),inverse=new Nt(),basis=new Nt(),skyMotion=new Nt();
const lastVP=new Nt(),lastEye=new X(),prevActor=new Float32Array(4);
const shadowScratch=[];
let sceneRef,depthRef,paintRef,depthPass,packTarget,packQuad,packCamera;
let submittedBuild=null;
const visibleLakes=new WeakMap(),weatherHistory=new Float32Array(11);
let outside,inside,insideKey="",campusRig=null,lightData=new Float32Array(64),lightColors=new Float32Array(64);
let drawing=false,queued=0,misses=0,settle=0,bypass=false,previousEye=null;
const canvas=document.createElement('canvas');
canvas.id="campus-dxr-surface";canvas.setAttribute("aria-hidden","true");
canvas.style.display="none";
const page=document.documentElement;
const overlay=document.createElement("style");
overlay.textContent="html.direct-campus,html.direct-campus body{background:transparent!important}html.direct-campus #view{opacity:0!important}";
document.head.append(overlay);
let direct=false,blit=null;
const viewport=new Float32Array([0,0,1,1]);
function restoreSurface(){
 if(canvas.style.display!=="none")canvas.style.display="none";
 if(page.classList.contains("direct-campus"))page.classList.remove("direct-campus");
}
function createBlit(){
 // Fallback for hosts without a transparent DirectComposition target.
 // Keep the final texture and program alive for the lifetime of this surface.
 const g=canvas.getContext("webgl2",{alpha:false,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:test,powerPreference:"high-performance"});
 if(!g)throw Error("WebGL2 display unavailable");
 const program=g.createProgram();
 const add=(type,s)=>{
  const shader=g.createShader(type);g.shaderSource(shader,"#version 300 es\n"+s);g.compileShader(shader);
  if(!g.getShaderParameter(shader,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(shader));
  g.attachShader(program,shader);g.deleteShader(shader);
 };
 add(g.VERTEX_SHADER,"void main(){gl_Position=vec4((gl_VertexID==1)?3.:-1.,(gl_VertexID==2)?3.:-1.,0.,1.);}");
 add(g.FRAGMENT_SHADER,"precision highp float;uniform highp sampler2D imageTex;out vec4 o;void main(){ivec2 p=ivec2(gl_FragCoord.xy);p.y=textureSize(imageTex,0).y-1-p.y;o=texelFetch(imageTex,p,0);}");
 g.linkProgram(program);
 if(!g.getProgramParameter(program,g.LINK_STATUS))throw Error(g.getProgramInfoLog(program));
 g.useProgram(program);g.disable(g.DITHER);
 const texture=g.createTexture();g.bindTexture(g.TEXTURE_2D,texture);
 g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.NEAREST);
 g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.NEAREST);
 let w=0,h=0;
 return ()=>{
  if(w!==OW||h!==OH){
   w=OW;h=OH;g.viewport(0,0,w,h);
   g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,w,h,0,g.RGBA,g.UNSIGNED_BYTE,null);
  }
  g.texSubImage2D(g.TEXTURE_2D,0,0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,new Uint8Array(mem,outStart,w*h*4));
  g.drawArrays(g.TRIANGLES,0,3);
 };
}
function displayFrame(hardware){
 if(hardware){
  if(!page.classList.contains("direct-campus"))page.classList.add("direct-campus");
  if(canvas.style.display!=="none")canvas.style.display="none";
 }else{
  if(!blit)blit=createBlit();
  blit();if(canvas.style.display!=="block")canvas.style.display="block";
  if(page.classList.contains("direct-campus"))page.classList.remove("direct-campus");
 }
}
// Shadow passes borrow the actual meshes. Always roll back in reverse order
// since a single depth material can be shared by multiple objects.
function shadowPass(meshes,scene,renderer,target,camera,near,high){
 const saved=shadowScratch,offset=saved.length,background=scene.background,lod=Wt.uLod.value,prior=renderer.getRenderTarget();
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
  for(let i=saved.length-6;i>=offset;i-=6){
   const mesh=saved[i],depth=saved[i+4];
   if(depth)depth.colorWrite=saved[i+5];
   mesh.material=saved[i+1];mesh.visible=saved[i+2];mesh.layers.mask=saved[i+3];
  }
  saved.length=offset;
  scene.background=background;Wt.uLod.value=lod;
  renderer.setRenderTarget(prior);
 }
}
function stageChanged(){
 // Invalidate any outstanding native reply before accepting the next frame.
 invalidate();
 // es.refresh() invalidated the near shadow cache. Refresh the far map too.
 es.setMood(za);
 me=true;
}
function setMode(which){
 mode=Math.min(maxMode,which);invalidate();shown=0;restoreSurface();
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
 if(Pi.width!==W||Pi.height!==H){renderer.setSize(W,H,false);invalidate();}
 if(canvas.width!==OW||canvas.height!==OH){canvas.width=OW;canvas.height=OH;restoreSurface();invalidate();}
 if(!canvas.isConnected)Pi.after(canvas);
 for(const prop of ["left","top","width","height"])canvas.style[prop]=Pi.style[prop];
 canvas.style.position="fixed";canvas.style.pointerEvents="none";
 const b=Pi.getBoundingClientRect();viewport.set([b.left/innerWidth,b.top/innerHeight,b.width/innerWidth,b.height/innerHeight]);
}
// Queue the programs from the actual render list before Three first asks
// for uniforms. Avoid compiling materials hidden by the existing PVS.
const linked=new WeakMap();
function warmList(list,world,camera,prepare){
 if(!world.isScene||!Ve.extensions.has("KHR_parallel_shader_compile"))return;
 for(let i=0;i<list.length;i++){
  const {object,material}=list[i];
  if(!material.isShaderMaterial||!object.layers.test(camera.layers))continue;
  // One material can be used by static meshes and by both kinds of
  // instance buffers. Three links separate programs for all three.
  const bit=object.isInstancedMesh?(object.instanceColor?4:2):1;
  const ready=linked.get(material)||0;
  if(ready&bit)continue;
  prepare(material,world,object);
  linked.set(material,ready|bit);
 }
}
// The Three.js render list is already sorted and visibility-tested. Combine
// only adjacent opaque ranges of the same original material and storage.
// There is no LOD or distance cutoff and no change to the DXR mesh list.
const identity=new Nt(),clip=new Nt(),planes=new Float64Array(24);
let ranges={starts:new Int32Array(2048),counts:new Int32Array(2048),n:0};
function visibleRuns(g){
 const {stride,boxes,pad,offsets}=g.userData.runs;
 const {start,count}=g.drawRange,step=g.index.array.BYTES_PER_ELEMENT;
 let n=ranges.n;
 const capacity=n+boxes.length/6;
 if(capacity>ranges.starts.length){
  for(const key of ["starts","counts"]){
   const a=new Int32Array(2*capacity);a.set(ranges[key]);ranges[key]=a;
  }
 }
 const {starts,counts}=ranges;
 blocks:for(let t=0,j=0;t<boxes.length;t+=6,j++){
  for(let p=0;p<24;p+=4){
   const a=planes[p],b=planes[p+1],c=planes[p+2];
   if(a*boxes[t+(a<0?0:3)]+b*boxes[t+(b<0?1:4)]+c*boxes[t+(c<0?2:5)]+planes[p+3]<-pad)continue blocks;
  }
  const i=offsets?offsets[j]:j*stride;
  const bytes=(start+i)*step,length=offsets?offsets[j+1]-i:Math.min(stride,count-i);
  if(n&&starts[n-1]+counts[n-1]*step===bytes)counts[n-1]+=length;
  else{starts[n]=bytes;counts[n++]=length;}
 }
 ranges.n=n;
}
function multiDraw(list,scene,camera,draw,override){
 if(override||!Ve.extensions.has("WEBGL_multi_draw"))return false;
 const m=clip.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse).elements;
 for(let i=0,p=0;i<3;i++)for(let sign=-1;sign<=1;sign+=2){
  const x=m[3]+sign*m[i],y=m[7]+sign*m[4+i],z=m[11]+sign*m[8+i];
  const r=Math.max(1e-32,Math.abs(x)+Math.abs(y)+Math.abs(z));
  planes[p++]=x/r;planes[p++]=y/r;planes[p++]=z/r;planes[p++]=(m[15]+sign*m[12+i])/r;
 }
 let lead=null;
 function flush(){
  if(lead&&ranges.n){
   const g=lead.geometry;
   g.userData.drawPacket=ranges;
   try{draw(lead.object,scene,camera,g,lead.material,null);}
   finally{g.userData.drawPacket=null;ranges.n=0;}
  }
  lead=null;
 }
 for(let k=0;k<list.length;k++){
  const item=list[k],g=item.geometry,m=item.material,o=item.object;
  if(!o.layers.test(camera.layers))continue;
  if(!g.userData.runs||m.transparent||m.wireframe||item.group||!o.matrixWorld.equals(identity)){
   flush();draw(o,scene,camera,g,m,item.group);continue;
  }
  if(lead&&(lead.geometry.index!==g.index||lead.material!==m))flush();
  lead??=item;visibleRuns(g);
 }
 flush();return true;
}
async function foliage(n){
 if(n.isCompressedTexture)return n;
 const t=n.image,c=document.createElement("canvas");
 c.width=t.width;c.height=t.height;
 const ctx=c.getContext("2d",{willReadFrequently:true});
 ctx.drawImage(t,0,0);
 const read=()=>({kind:"mips",width:c.width,height:c.height,pixels:ctx.getImageData(0,0,c.width,c.height).data});
 const job=read(),a=await nativeAssetJob(job,[job.pixels.buffer],read);
 if(test)verify.matchFoliage?.(c,a);
 const h=new hn(a[0].data,a[0].width,a[0].height,On);
 h.mipmaps=a;h.generateMipmaps=false;h.minFilter=Yn;h.magFilter=pe;h.anisotropy=8;h.needsUpdate=true;
 zv(n);t.close?.();return fr(h);
}
// Expand an indexed mesh already in world space without three attribute
// method calls and a redundant 4x4 multiply per vertex. Byte pigments are
// either already sRGB (walks) or linear (campus). Use the same quantizer.
const encoded8=Uint8Array.from({length:256},(_,i)=>{
 const x=i/255;
 return Math.round(255*(x<=.0031308?12.92*x:1.055*Math.pow(x,1/2.4)-.055));
});
function asByte(x){return Math.min(255,Math.max(0,Math.round(255*x)))||0;}
function emitStatic(out,bits,at,positions,index,start,end,colors,step,linear,base,tag,tone,tiles){
 const float=colors instanceof Float32Array;
 for(let t=start;t<end;t+=3){
  const i=index[t],j=index[t+1],k=index[t+2];
  if(tone){
   const kind=Math.round(tone[i*4+3]);
   if(kind===11||kind===19){
    const a=i*3,b=j*3,c=k*3;
    tiles.triangle(positions[a],positions[a+1],positions[a+2],
                   positions[b],positions[b+1],positions[b+2],
                   positions[c],positions[c+1],positions[c+2]);
    continue;
   }
  }
  let rgb=base;
  if(colors){
   const s=i*step;
   rgb=float?asByte(colors[s])|(asByte(colors[s+1])<<8)|(asByte(colors[s+2])<<16)
             :linear?encoded8[colors[s]]|(encoded8[colors[s+1]]<<8)|(encoded8[colors[s+2]]<<16)
             :colors[s]|(colors[s+1]<<8)|(colors[s+2]<<16);
  }
  const value=rgb|(tag<<24),a=i*3,b=j*3,c=k*3;
  // The original point transform adds +0, including to a -0 component.
  out[at]=positions[a]+0;out[at+1]=positions[a+1]+0;out[at+2]=positions[a+2]+0;bits[at+3]=value;
  out[at+4]=positions[b]+0;out[at+5]=positions[b+1]+0;out[at+6]=positions[b+2]+0;bits[at+7]=value;
  out[at+8]=positions[c]+0;out[at+9]=positions[c+1]+0;out[at+10]=positions[c+2]+0;bits[at+11]=value;
  at+=12;
 }
 return at;
}
// Walks and ordinary rooms are mutually exclusive. Share their native
// scene slot, leaving the much larger campus TLAS in the other slot.
// Reuse it only if its source meshes, stage membership, attributes and
// world transforms are still identical. This runs on a return, never per frame.
let campusCache=null;
function campusState(world,checkAgainst){
 const data=checkAgainst?.data??[];
 let index=0,same=true;
 function track(v){
  if(!checkAgainst)data.push(v);
  else if(data[index++]!==v)same=false;
 }
 function attribute(a){
  track(a);
  if(a){track(a.version);track(a.array);track(a.itemSize);track(a.normalized);}
 }
 world.traverse(o=>{
  if(!same||!o.isMesh||o.isInstancedMesh||o.isSkinnedMesh||o.userData.noShadow)return;
  const g=o.geometry,a=g?.attributes,m=o.material;
  if(!a?.position||!m?.userData?.depth||a.shade||a.skinIndex||a.skinWeight||g.isInstancedBufferGeometry)return;
  track(o);track(o.name);track(o.userData.group);track(g);track(g.drawRange.start);track(g.drawRange.count);
  track(m);track(m.defines?.KIND);track(m.transparent);track(m.alphaTest);track(m.depthWrite);track(m.alphaToCoverage);
  attribute(g.index);attribute(a.position);attribute(a.tone);
  attribute(a.ink||a.parkTone||a.pigment||a.paint||a.color);
  const matrix=o.matrixWorld.elements;
  for(let j=0;j<16;j++)track(matrix[j]);
 });
 if(checkAgainst)return same&&index===data.length;
 return {world,data};
}
function plainFloat(v){
 return !v.isInterleavedBufferAttribute&&!v.normalized&&v.array instanceof Float32Array;
}
function geometry(scene,room){
 // Static opaque triangles only. Skinned actors and alpha-cutout foliage
 // retain the original shading, so no solid leaf cards enter the BVH.
 const countMax=(256*MB-meshStart)/4;
 const out=new Float32Array(mem,meshStart,countMax),bits=new Uint32Array(mem,meshStart,countMax);
 let cursor=0,water=0,glass=0;
 const tiles=makeNativeWaterBounds();
 const corners=new Float32Array(9);
 scene.updateMatrixWorld(true);
 const visit=o=>{
  if(o.userData.group==="tedoriMotion"||!o.isMesh||o.isSkinnedMesh||o.isInstancedMesh||o.userData.noShadow)return;
  const g=o.geometry,a=g?.attributes,p=a?.position,m=o.material;
  if(!p||g.isInstancedBufferGeometry||a.skinWeight||!m||m.isSpriteMaterial||a.shade||a.skinIndex)return;
  if(!room&&!m.userData?.depth)return;
  const tag=(m.defines?.KIND===6||/window|glass/.test(o.name))?1:0;
  if(!tag&&(m.transparent||m.alphaTest>0||m.depthWrite===false))return;
  const idx=g.index?.array,n=idx?idx.length:p.count;
  const start=g.drawRange?.start||0,stop=Math.min(n,start+(g.drawRange?.count??Infinity));
  const count=Math.floor((stop-start)/3)*3;
  if(!count||cursor+count*4>out.length)return;
  const e=o.matrixWorld.elements,attr=a.ink||a.parkTone||a.pigment||a.paint||a.color;
  const tint=tag===1?0xcaa887:/trunk|wood/.test(o.name)?0x655f7a:/grass|lawn/.test(o.name)?0x759c89:0xb5bbc6;
  if(tag===1)glass+=count/3;
  let pigment=tint;
  const display=!!(a.ink||a.parkTone);
  const channel=x=>{
   let y=display?x:x<=.0031308?12.92*x:1.055*Math.pow(x,1/2.4)-.055;
   return Math.min(255,Math.max(0,Math.round(255*y)))||0;
  };
  const tone=!room&&a.tone?.itemSize===4?a.tone:null;
  const packed=!attr||attr.itemSize>=3&&!attr.isInterleavedBufferAttribute&&
   (attr.array instanceof Uint8Array&&attr.normalized||display&&plainFloat(attr));
  if(idx&&packed&&o.matrixWorld.equals(identity)&&p.itemSize===3&&plainFloat(p)&&(!tone||plainFloat(tone))){
   const end=emitStatic(out,bits,cursor,p.array,idx,start,start+count,attr?.array,attr?.itemSize,!display,tint,tag,tone?.array,tiles);
   water+=(cursor+count*4-end)/12;cursor=end;
   return;
  }
  for(let i=start;i<start+count;i++){
   if(tone&&(i-start)%3===0){
    const kind=Math.round(tone.getW(idx?idx[i]:i));
    // Exclude only the liquid triangles. Keep mixed-in rocks and bridges.
    if(kind===11||kind===19){
     for(let q=0;q<3;q++){
      const a=idx?idx[i+q]:i+q,x=p.getX(a),y=p.getY(a),z=p.getZ(a);
      corners[q*3  ]=x*e[0]+y*e[4]+z*e[8]+e[12];
      corners[q*3+1]=x*e[1]+y*e[5]+z*e[9]+e[13];
      corners[q*3+2]=x*e[2]+y*e[6]+z*e[10]+e[14];
     }
     tiles.triangle(...corners);water++;i+=2;continue;
    }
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
 if(water)visibleLakes.set(scene,tiles);else visibleLakes.delete(scene);
 log("Mesh "+ui[224]+"  glass="+glass+" water="+water);
 return cursor>0;
}
const lampDirection=new X();
let lastRig=null,lightRevision=-1,lightCount=0;
function selectLights(eye,night,dusk,localDay){
 // A missing local rig must never pull in lamps from the campus.
 const local=!!sceneRef.userData.localLighting;
 const rig=local?sceneRef.userData.lightRig:(!kt?campusRig:null);
 if(!rig||(!localDay&&night+dusk<.001)){
  if(lastRig){lightData.fill(0);lightColors.fill(0);lastRig=null;}
  return 0;
 }
 oe.getWorldDirection(lampDirection);
 const near=rig.choose(eye,lampDirection);
 if(rig===lastRig&&rig.revision===lightRevision)return lightCount;
 lastRig=rig;lightRevision=rig.revision;
 const count=lightCount=Math.min(16,near.length);
 lightData.fill(0,count*4);lightColors.fill(0,count*4);
 for(let i=0;i<count;i++){
  const {x,y,z,r,rgb,power}=near[i];
  const k=i*4;
  lightData[k]=x;lightData[k+1]=y;lightData[k+2]=z;lightData[k+3]=Math.min(5.8,power);
  lightColors[k]=rgb[0];lightColors[k+1]=rgb[1];lightColors[k+2]=rgb[2];lightColors[k+3]=r;
 }
 return count;
}
function cacheLights(list){
 const rgb=new Ot();
 const raw=Array.from(list,([x,y,z,r,c,power])=>{
  rgb.set(c);
  return [x,y+.72,z,r*1.5,rgb.r,rgb.g,rgb.b,Math.max(.08,power*1.55)];
 });
 campusRig=makeNativeRig(raw,16);
 log("Source lamps "+raw.length);
}
// Advance optical history on capture, never on RAF or an attempted render.
// The PBO, WebGPU and VideoFrame paths queue exactly the same two planes.
let movingScene=false,priorMoving=false,priorLand=0,priorJx=0,priorJy=0;
let motionWorld=null;
const protectedAlpha=[],storedMotionEye=new Float32Array(3);
function holdAlpha(material){
 // Standard straight-alpha RGB, destination alpha unchanged. This preserves
 // the visible fish's metadata through both acrylic and transient weather.
 if(!material?.transparent||material.depthWrite||material.blending!==1||material.premultipliedAlpha)return;
 protectedAlpha.push(material,material.blendSrcAlpha,material.blendDstAlpha);
 material.blending=5;material.blendSrcAlpha=200;material.blendDstAlpha=201;
}
function holdOverlay(event){holdAlpha(event.child.material);}
function releaseAlpha(){
 if(!motionWorld)return;
 motionWorld.removeEventListener("childadded",holdOverlay);motionWorld=null;
 for(let i=0;i<protectedAlpha.length;i+=3){
  const m=protectedAlpha[i];m.blending=1;
  m.blendSrcAlpha=protectedAlpha[i+1];m.blendDstAlpha=protectedAlpha[i+2];
 }
 protectedAlpha.length=0;
}
function motion(scene,U,materials){
 if(!drawing||!shown||(mode<2&&!(test&&verify.deformVectors)))return;
 const now=U.wxLand.value[3];
 const previous=prevVP&&Math.abs(now-priorLand)<.5?priorLand:now;
 const data=U.motionFrame.value;
 data[0]=W*.5;data[1]=-H*.5;data[2]=previous;data[3]=1;
 U.motionClip.value.copy(prevVP||viewProjection);
 movingScene=true;motionWorld=scene;
 holdAlpha(materials.get("glass"));holdAlpha(materials.get("mist"));
 scene.addEventListener("childadded",holdOverlay);
}
function packDepth(gl,sink){
 if(!depthPass){
  const shader=Ar(`
   uniform highp sampler2D rawDepth,paint;
   uniform bool exterior,moving;
   void main(){
    ivec2 p=ivec2(gl_FragCoord.xy);
    highp uint z=uint(round(texelFetch(rawDepth,p,0).r*16777215.));
    float tag=exterior?texelFetch(paint,p,0).a:1.;
    float a=moving&&tag<0.?float((packHalf2x16(vec2(-tag,0.))-1024u)%246u):round(255.*tag);
    if(moving&&tag>=2.)a=float((packHalf2x16(vec2(tag,0.))-16384u)%123u);
    o=vec4(float(z&255u),float((z>>8)&255u),float((z>>16)&255u),a)/255.;
   }`,{rawDepth:se(null),paint:se(null),exterior:se(false),moving:se(false)});
  depthPass=new $n();packCamera=new Uo();packQuad=new Ft(new bn(2,2),shader);packQuad.frustumCulled=false;
  depthPass.add(packQuad);packTarget=new un(W,H,{depthBuffer:false});
 }
 if(packTarget.width!==W||packTarget.height!==H)packTarget.setSize(W,H);
 packQuad.material.uniforms.rawDepth.value=depthRef;
 packQuad.material.uniforms.paint.value=paintRef||depthRef;
 packQuad.material.uniforms.exterior.value=!!paintRef;
 packQuad.material.uniforms.moving.value=movingScene;
 const prior=Ve.getRenderTarget();Ve.setRenderTarget(sink?null:packTarget);
 try{
  Ve.render(depthPass,packCamera);
  if(sink)sink();else gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,W*H*4);
 }finally{Ve.setRenderTarget(prior);}
}
// Transfer the two WebGL planes without blocking the JS thread on
// getBufferSubData. The raw byte order matters: RGB is the packed depth,
// alpha is a material mask. Do not unpremultiply, rescale or colour-correct.
// copyExternalImageToTexture takes a snapshot at each call. The original
// post pass overwrites the temporary depth image before the canvas is shown.
function mappedReader(){
 let device=null,atlas=null,width=0,height=0,row=0,requested=false;
 let depthTime=null,reference=null,attrs=false,validated=false;
 const pool=[];
 function destroy(){
  for(const s of pool)s.buffer.destroy();
  pool.length=0;atlas?.destroy();atlas=null;
 }
 function disable(why){
  const old=device;
  if(!old)return;
  device=null;depthTime=null;reference=null;
  invalidate();destroy();old.destroy();me=true;
  log("Using WebGL2 PBO: "+why);
 }
 async function start(){
  if(requested||!navigator.gpu)return;
  requested=true;
  try{
   const adapter=await navigator.gpu.requestAdapter({powerPreference:"high-performance"});
   if(!adapter||adapter.info?.isFallbackAdapter)return;
   const dev=await adapter.requestDevice();
   dev.lost.then(info=>{if(device===dev)disable(info.message||"reader device lost");});
   dev.onuncapturederror=e=>{if(device===dev)disable(e.error.message);};
   device=dev;
  }catch(e){log("Using WebGL2 PBO: "+e.message);}
 }
 function plane(z){
  device.queue.copyExternalImageToTexture({source:Pi,flipY:true},
    {texture:atlas,origin:[0,z?H:0],premultipliedAlpha:true},[W,H]);
  if(reference){
   const {w,h,x,y}=reference;
   const bytes=new Uint8Array(w*h*4);
   Ve.getContext().readPixels(x,y,w,h,Ve.getContext().RGBA,Ve.getContext().UNSIGNED_BYTE,bytes);
   reference[+z]=bytes;
  }
 }
 function depth(){
  if(!device||depthRef?.image.width!==W||depthRef?.image.height!==H)return;
  try{
   if(!attrs){
    const opt=Ve.getContext().getContextAttributes();
    if(!opt?.alpha||!opt.premultipliedAlpha){disable("canvas changes packed bytes");return;}
    attrs=true;
   }
   const t=performance.now();
   if(!atlas||W!==width||H!==height){
    destroy();width=W;height=H;row=Math.ceil(W/64)*256;
    atlas=device.createTexture({label:"DXR colour and depth",size:[W,H*2],format:"rgba8unorm",
     usage:GPUTextureUsage.COPY_SRC|GPUTextureUsage.COPY_DST|GPUTextureUsage.RENDER_ATTACHMENT});
   }
   // Validate the actual drawing buffer at first use. The regression test
   // compares both complete planes, including right-edge row padding.
   if(!validated){
    const full=test&&verify.transferTest;
    reference={x:full?0:W>>2,y:full?0:H>>2,w:full?W:Math.min(24,W>>1),h:full?H:Math.min(24,H>>1)};
   }else reference=null;
   packDepth(null,()=>plane(true));
   depthTime=performance.now()-t;
  }catch(e){disable(e.message);}
 }
 function finish(){
  if(depthTime==null||!device)return null;
  let s;
  try{
   const t=performance.now();
   plane(false);
   s=pool.pop()||{reader:true,row,w:W,h:H,bytes:W*H*8,ui:new Uint32Array(1024),
    buffer:device.createBuffer({label:"DXR async input",size:row*H*2,usage:GPUBufferUsage.MAP_READ|GPUBufferUsage.COPY_DST})};
   const enc=device.createCommandEncoder();
   enc.copyTextureToBuffer({texture:atlas},{buffer:s.buffer,bytesPerRow:row},[W,2*H]);
   device.queue.submit([enc.finish()]);
   s.active=true;s.ready=false;s.check=reference;
   s.depth=depthTime;s.color=performance.now()-t;
   s.timeout=setTimeout(()=>{if(s.active)disable("read timeout");},5000);
   s.buffer.mapAsync(GPUMapMode.READ).then(()=>{
    if(s.active){clearTimeout(s.timeout);s.ready=true;poll();}
   },e=>{if(s.active)disable(e.message);});
   return s;
  }catch(e){
   if(s)releaseMapped(s);
   disable(e.message);return null;
  }finally{reference=null;depthTime=null;}
 }
 function copy(s){
  const data=new Uint8Array(s.buffer.getMappedRange()),dst=frameBytes(s.bytes);
  if(s.row===4*s.w)dst.set(data);
  else for(let i=0;i<s.h*2;i++)dst.set(data.subarray(i*s.row,i*s.row+4*s.w),i*4*s.w);
  if(s.check&&!validated){
   const {x,y,w,h}=s.check;
   for(let z=0;z<2;z++)for(let j=0;j<h;j++){
    const offset=4*((y+j+z*s.h)*s.w+x);
    for(let k=0;k<4*w;k++)if(dst[offset+k]!==s.check[z][4*w*j+k])
     throw Error("non-identical WebGL plane "+z);
   }
   validated=true;log("WebGPU async input, verified "+(8*w*h)+" bytes");
  }
 }
 function releaseMapped(s){
  clearTimeout(s.timeout);s.active=false;s.check=null;s.world=null;
  if(!s.ready||!device||pool.length>=2||s.w!==width||s.h!==height)s.buffer.destroy();
  else{s.buffer.unmap();pool.push(s);}
 }
 return {start,depth,finish,copy,disable,release:releaseMapped,
  reset(){attrs=false;validated=false;depthTime=null;reference=null;destroy();},
  get active(){return !!device;}};
}
const reader=mappedReader();
// Send two lossless RGBA snapshots directly to WebView2. The native side
// joins them by (document, frame), never by callback order. Only the first
// sample (or explicit validation) reads pixels back into system memory.
function textureReader(){
 const streams=[],pool=[];
 let page=0,stamp=0,live=false,slot=null,validated=false;
 function disable(why){
  if(!live)return;
  live=false;slot=null;
  log("Texture stream stopped: "+why);
  for(const {id,track,writer} of streams){
   try{host.unregisterTextureStream(id)?.catch?.(()=>{});}catch{}
   track.stop();writer.close().catch(()=>{});
  }
  streams.length=0;
  invalidate();reader.start();me=true;
 }
 async function start(id){
  if(!id||!host.registerTextureStream||!window.MediaStreamTrackGenerator||!window.VideoFrame){
   reader.start();return;
  }
  live=true;page=id;
  try{
   for(const id of ["hasu-color","hasu-depth"]){
    const track=new MediaStreamTrackGenerator({kind:"video"}),writer=track.writable.getWriter();
    streams.push({id,track,writer});
    await host.registerTextureStream(id,track);
   }
   log("Texture streams bound");
  }catch(e){disable(e.message);}
 }
 function plane(z){
  const frame=new VideoFrame(Pi,{timestamp:page*4294967296+slot.stamp});
  if(frame.format!=="RGBA"||frame.codedWidth!==W||frame.codedHeight!==H){
   const fmt=frame.format;frame.close();throw Error("Unexpected frame "+fmt);
  }
  streams[z].writer.write(frame).then(()=>frame.close(),e=>{frame.close();disable(e.message);});
  if(slot.check){
   const {w,h}=slot.check,gl=Ve.getContext();
   const data=new Uint8Array(4*w*h);
   gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,data);
   slot.check[z]=data;
  }
 }
 function depth(){
  slot=null;
  if(!live||streams.length<2||depthRef?.image.width!==W||depthRef?.image.height!==H)return;
  try{
   const t=performance.now();
   slot=pool.pop()||{texture:true,ui:new Uint32Array(1024)};
   slot.stamp=++stamp;
   if(!validated){
    const full=test&&verify.textureTest;
    slot.check={w:full?W:Math.min(32,W),h:full?H:Math.min(32,H)};
   }
   packDepth(null,()=>plane(1));
   slot.depth=performance.now()-t;
  }catch(e){disable(e.message);}
 }
 function finish(){
  if(!slot)return null;
  try{
   const t=performance.now();plane(0);
   slot.color=performance.now()-t;
   const s=slot;slot=null;return s;
  }catch(e){disable(e.message);return null;}
 }
 function header(s){
  s.ui[257]=s.stamp;
  if(s.check){
   const {w,h}=s.check;
   s.ui[258]=w;s.ui[259]=h;
   // A pending mapped upload can still own the other bank during a switch.
   const dst=frameBytes(8*w*h);
   dst.set(s.check[0]);dst.set(s.check[1],4*w*h);
   validated=true;
  }
 }
 function release(s){s.check=null;s.world=null;s.key="";if(pool.length<2)pool.push(s);}
 return {start,depth,finish,header,disable,release,reset(){validated=false;slot=null;},get active(){return live&&streams.length===2;}};
}
const texture=textureReader();


function radical(i,base){
 let sum=0,p=1;
 while(i>0){p/=base;sum+=p*(i%base);i=Math.floor(i/base);}
 return sum;
}
// Two GPU-owned PBOs, one native-owned shared frame. No transfer touches
// shared pixels while the worker may be reading them. Fences are polled only.
const transfers=[],freeSlots=[];
let pollTask=0,epochKey="",frameTime=0,costInfo=[0,0,0,0,0,0],directWater=false;
function invalidate(){
 version++;history="";seq=0;settle=0;prevVP=null;previousEye=null;
 if(busy){pending=true;send("invalidate");}
 while(transfers.length)release(transfers.shift());
}
function release(slot){
 slot.campus=null;
 if(slot.texture){texture.release(slot);return;}
 if(slot.reader){reader.release(slot);return;}
 const gl=slot.gl;
 if(slot.sync)gl.deleteSync(slot.sync);
 slot.sync=null;
 // The GL command stream is ordered, even when this transfer was dropped.
 slot.world=null;slot.key="";
 if(freeSlots.length<2)freeSlots.push(slot);else gl.deleteBuffer(slot.handle);
}
function schedulePoll(){
 if(!pollTask&&!busy&&transfers.length&&!transfers[0].reader)pollTask=setTimeout(poll,0);
}
function bridgeError(e){
 log("Frame transport: "+String(e.stack||e));
 invalidate();maxMode=0;setMode(0);
}
// The worker returns the next safe upload bank in the last control word.
function frameBytes(bytes){return new Uint8Array(mem,4096+ui[1023],bytes);}
function poll(){
 pollTask=0;
 try{
  if(busy)return;
  while(transfers.length&&(!mode||transfers[0].epoch!==version))release(transfers.shift());
  if(!transfers.length)return;
  const slot=transfers[0],gl=slot.gl;
  const t0=performance.now();
  if(slot.texture)texture.header(slot);
  else if(slot.reader){
   if(!slot.ready)return;
   try{reader.copy(slot);}catch(e){reader.disable(e.message);return;}
  }else{
   const status=gl.clientWaitSync(slot.sync,0,0);
   if(status===gl.TIMEOUT_EXPIRED){schedulePoll();return;}
   if(status===gl.WAIT_FAILED)throw Error("Pixel pack fence failed");
   gl.bindBuffer(gl.PIXEL_PACK_BUFFER,slot.handle);
   try{gl.getBufferSubData(gl.PIXEL_PACK_BUFFER,0,frameBytes(slot.bytes));}
   finally{gl.bindBuffer(gl.PIXEL_PACK_BUFFER,null);}
  }
  transfers.shift();
  slot.ui[1023]=ui[1023];
  slot.ui[256]=+(test&&verify.transferTest&&!!slot.check);
  ui.set(slot.ui);
  if(test){
   costInfo[0]=slot.color;costInfo[1]=slot.depth;costInfo[2]=performance.now()-t0;
   costInfo[4]=t0-slot.booked;costInfo[5]=transfers.length;
  }
  if(slot.ui[226]){
   // A reload or a failed build must not leave an optimistic JS cache hit.
   submittedBuild={world:slot.world,key:slot.key,room:slot.ui[225],campus:slot.campus};
   if(submittedBuild.room||slot.ui[230]){
    inside=null;insideKey="";
    if(outside!==campusCache?.world)outside=null;
   }else {outside=null;campusCache=null;}
  }
  directWater=slot.animate;
  queued=slot.epoch;release(slot);busy=true;if(test)frameTime=performance.now();send("frame");
 }catch(e){bridgeError(e);}
}
function packPixels(){
 const gl=Ve.getContext(),bytes=W*H*8;
 const slot=freeSlots.pop()||{gl,handle:gl.createBuffer(),ui:new Uint32Array(1024)};
 if(!slot.handle)throw Error("Cannot allocate readback ring");
 gl.bindBuffer(gl.PIXEL_PACK_BUFFER,slot.handle);
 try{
  if(slot.bytes!==bytes){
   gl.bufferData(gl.PIXEL_PACK_BUFFER,bytes,gl.STREAM_READ);
   slot.bytes=bytes;
  }
  const t=performance.now();
  gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,0);
  const z=performance.now();slot.color=z-t;
  packDepth(gl);
  slot.sync=gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE,0);gl.flush();
  slot.depth=performance.now()-z;
  if(!slot.sync)throw Error("Cannot fence pixels");
 }finally{gl.bindBuffer(gl.PIXEL_PACK_BUFFER,null);}
 return slot;
}
function capture(vp,jx,jy){
 if(!depthRef||!sceneRef||depthRef.image.width!==W||depthRef.image.height!==H){
  if(misses++<4)log("No depth "+depthRef?.image?.width+" "+W+" "+Pd());
  restoreSurface();return;
 }
 const room=!!kt,stage=room?0:(co.state?.()??0),local=!!sceneRef.userData.localLighting;
 const id=room?Pd():Pd()+",live="+stage,time=performance.now(),eye=oe.position;
 if(!room&&!local&&outside!==sceneRef&&campusCache?.world===sceneRef){
  sceneRef.updateMatrixWorld(true);
  if(campusState(sceneRef,campusCache)){
   outside=sceneRef;
   if(test)log("Reused campus TLAS");
  }
 }
 const build=room?(inside!==sceneRef||insideKey!==id):outside!==sceneRef;
 if(build&&(busy||transfers.length)){pending=true;return;}
 if(build&&!geometry(sceneRef,room)){restoreSurface();return;}
 const clock=campusWeather.uniforms.wxLand.value[3];
 const cut=history!==id||build||time-last>500||!prevVP||previousEye?.distanceTo(eye)>3||
           (movingScene&&Math.abs(clock-priorLand)>.5);
 if(cut||!prevVP.equals(vp))settle=mode===3?8:18;
 previousEye=lastEye.copy(eye);
 const mask=stage===1?3:stage===2?5:1;
 const epoch=version,mapped=texture.active?texture.finish():reader.finish();
 if(epoch!==version)return;
 const slot=mapped||packPixels();slot.booked=performance.now();
 const words=slot.ui,f=slot.floats??=new Float32Array(words.buffer);
 words.fill(0);
 slot.animate=!!sceneRef.userData.surfaceMotion||!!visibleLakes.get(sceneRef)?.visible(vp,eye,113);
 words[0]=W;words[1]=H;words[2]=OW;words[3]=OH;
 words[4]=seq;words[5]=+cut;words[6]=mask;words[7]=+(mode>=2);
 if(build){
  words[224]=ui[224];words[227]=ui[227];words[228]=ui[228];
  slot.world=sceneRef;slot.key=id;
  if(!room&&!local)slot.campus=campusState(sceneRef);
 }
 words[225]=+room;words[226]=+build;words[230]=+local;
 f[8]=eye.x;f[9]=eye.y;f[10]=eye.z;f[11]=1;
 const U=sceneRef.userData.lightingUniforms;
 const sun=U?.sun.value??Wt.uSunDir.value;
 f[12]=sun.x;f[13]=sun.y;f[14]=sun.z;
 f[16]=U?.dawn.value??Wt.uDawn.value;f[17]=U?.dusk.value??Wt.uDusk.value;
 f[18]=U?.night.value??+(Wt.uNight.value>.8);f[19]=+room;
 f[20]=jx;f[21]=jy;f[22]=Math.min(100,Math.max(1,time-last));f[23]=Wt.uTime.value;
 f.set(inverse.copy(vp).invert().elements,24);f.set(vp.elements,40);f.set((cut?vp:prevVP).elements,56);
 const sceneMode=U?.sceneMode?.value;
 words[229]=selectLights(eye,f[18],f[17],local&&(sceneMode===4||sceneMode===5||U?.roomCount?.value>0));
 f[15]=sceneMode??0;
 f.set(lightData,72);f.set(lightColors,144);
 if(!cut)f.set(prevActor,140);
 if(povCurrent&&viewMode===3){
  prevActor[0]=_t.x;prevActor[1]=_t.y+.85;prevActor[2]=_t.z;prevActor[3]=.96;
 }else prevActor.fill(0);
 f.set(prevActor,136);if(cut)f.set(prevActor,140);
 const weather=campusWeather.uniforms;
 f.set(weather.wxSeason.value,208);f.set(weather.wxAir.value,212);
 f.set(weather.wxLand.value,216);f.set(weather.wxWind.value,220);
 // Ordinary campus rooms have no outdoor material layers. The local walks
 // use per-pixel coverage so an open door can still show weather outdoors.
 if(room&&!local)f.fill(0,208,219);
 f.set(viewport,236);
 // Keep the inverse camera basis relative to the eye. The fourth row and
 // translation are zero, so last frame's position cannot move a sky ray.
 const rotation=basis.copy(oe.matrixWorld);rotation.elements.fill(0,12,16);
 f.set(skyMotion.multiplyMatrices(cut?vp:prevVP,rotation).multiply(oe.projectionMatrixInverse).elements,240);
 words[235]=test&&verify.deformVectors?3:+(test&&verify.motionVectors===true);
 if(movingScene){
  words[260]=1;words[261]=+(!cut&&priorMoving);
  f[262]=priorJx;f[263]=priorJy;
  f.set(storedMotionEye,264);
  storedMotionEye[0]=eye.x;storedMotionEye[1]=eye.y;storedMotionEye[2]=eye.z;
 }
 priorMoving=movingScene;priorLand=clock;priorJx=jx;priorJy=jy;
 if(cut&&test)log("Frame "+id+" eye="+eye.toArray()+" mood="+Array.from(f.slice(16,20))+" lamp="+Array.from(lightData.slice(0,4))+
   " count="+words[229]+" local="+local+" climate="+Array.from(f.slice(208,224),x=>x.toFixed(2)).join());
 history=id;prevVP=lastVP.copy(vp);last=time;
 slot.epoch=version;transfers.push(slot);seq++;if(slot.texture)poll();else schedulePoll();
}
function climateJump(){
 const {wxSeason,wxAir,wxLand}=campusWeather.uniforms;
 let jump=false;
 for(let i=0;i<11;i++){
  const v=(i<4?wxSeason:i<8?wxAir:wxLand).value[i%4];
  if(Math.abs(v-weatherHistory[i])>.295)jump=true;
  weatherHistory[i]=v;
 }
 return jump;
}
function draw(render){
 if(bypass!==!!(tn||_n))Ua();
 if(test&&verify.started){
  Wt.uTime.value=17.5;
  verify.syncWeather?.();
 }
 if(!mode||!mem||_n||tn||ro||!W){
  restoreSurface();if(history||transfers.length)invalidate();
  render();if(test)verify.original();return;
 }
 const key=Pd()+"|"+(co.state?.()??0);
 if(climateJump()||key!==epochKey){invalidate();epochKey=key;}
 if(transfers.length&&!busy){clearTimeout(pollTask);poll();}
 // Texture callbacks arrive in bursts if two frames compete for WebView.
 // Submit one at a time here. D3D12 can still overlap two GPU submissions.
 if(texture.active?busy:transfers.length+(busy&&reader.active?1:0)>=2){pending=true;return;}
 depthRef=sceneRef=paintRef=null;drawing=true;movingScene=false;
 if(test)verify.beforeFrame?.(seq);
 oe.updateMatrixWorld(true);
 const original=projection.copy(oe.projectionMatrix),vp=viewProjection.multiplyMatrices(original,oe.matrixWorldInverse);
 const period=mode===3?8:18;
 const jx=mode>=2?radical(seq%period+1,2)-.5:0,jy=mode>=2?radical(seq%period+1,3)-.5:0;
 oe.projectionMatrix.elements[8]+=jx*2/W;oe.projectionMatrix.elements[9]-=jy*2/H;
 oe.projectionMatrixInverse.copy(oe.projectionMatrix).invert();
 try{render();}
 finally{drawing=false;releaseAlpha();oe.projectionMatrix.copy(original);oe.projectionMatrixInverse.copy(original).invert();}
 try{capture(vp,jx,jy);}catch(e){bridgeError(e);}
}
// A restored WebGL context has a new namespace for PBOs, programs and fences.
function resetContext(event){
 const display=event.target===canvas;
 if(!display&&event.target!==Pi)return;
 if(event.type==="webglcontextlost")event.preventDefault();
 if(display)blit=null;
 else{
  clearTimeout(pollTask);pollTask=0;invalidate();freeSlots.length=0;
  texture.reset();reader.reset();depthPass=packTarget=packQuad=packCamera=null;
 }
 restoreSurface();me=true;
}
document.addEventListener("webglcontextlost",resetContext,true);
document.addEventListener("webglcontextrestored",resetContext,true);
host.addEventListener("sharedbufferreceived",event=>{
 mem=event.getBuffer();ui=new Uint32Array(mem,0,1024);f32=new Float32Array(mem,0,1024);
 const info=event.additionalData;
 maxMode=Number(info.mode??info);direct=!!info.direct;
 if(info.asyncInput!==false)texture.start(info.texturePage);
 log("Bridge "+mem.byteLength+" modes "+maxMode+" DXGI "+direct);
 setMode(maxMode);
});
host.addEventListener("message",e=>{
 if(e.data==="textureOff"){
  busy=false;submittedBuild=null;texture.disable("native fallback");me=true;return;
 }
 if(test&&e.data==="captured"){send("exit");return;}
 if(["done","presented","dropped","retry"].includes(e.data)){
  busy=false;
  const ok=e.data==="done"||e.data==="presented";
  if(submittedBuild){
   const {world,key,room,campus}=submittedBuild;submittedBuild=null;
   if(ok){
    if(room){inside=world;insideKey=key;}
    else{outside=world;if(campus)campusCache=campus;}
   }
  }
  if(!ok){invalidate();pending=true;}
  if(ok&&queued===version&&mode){
   direct=e.data==="presented";
   if(test)costInfo[3]=performance.now()-frameTime;
   try{displayFrame(direct);}catch(error){bridgeError(error);return;}
   shown++;
   if(test)verify.frame();
  }
  if(pending||(mode>=2&&settle-->0)||(!kt&&mode&&!bypass&&((direct||ui[230])?directWater:ui[231]>0))||test)me=true;
  pending=false;
  if(transfers.length)poll();
 }else if(e.data==="native"||e.data==="off"){
  busy=false;submittedBuild=null;
  maxMode=e.data==="native"?1:0;setMode(Math.min(mode,maxMode));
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
 // Keep the raster and DXR weather inputs in phase across screenshot runs.
 // The separate weather and motion tests supply their own verify objects.
 wind:[.63,.425,.76,12],
 syncWeather(){
  const {wxLand,wxWind}=campusWeather.uniforms;
  wxLand.value[3]=Wt.uTime.value;
  wxWind.value.set(this.wind);
 },
 spots:[["stage","night"],["avenue","day"],["garden","dusk"],["classroom","day"]],
 save(surface,suffix){
  const label=this.spots[this.index].join("-")+"-"+suffix;
  send("snap:"+label+","+surface.toDataURL("image/png").split(",")[1]);
 },
 start(){
  if(!co.show||!Ve||document.getElementById("loading")||!shown){setTimeout(()=>this.start(),200);return;}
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
return {draw,size,shadowPass,stageChanged,multiDraw,foliage,warmList,record(scene,depth,paint){if(drawing){sceneRef=scene;depthRef=depth;paintRef=paint;if(texture.active)texture.depth();else reader.depth();}},
  motion,lamps:cacheLights};
