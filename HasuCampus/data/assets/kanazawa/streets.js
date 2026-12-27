import {readAsset,installMeshes} from "./jobs.js";
// Each walk owns its own geometry, shadows, water, floor, acoustic anchors and camera.
// The asset stream is local, metres, little endian. See studio.py for the exporter.
import {climate} from "../climate.js";
import {common} from "./park.js";
import {makeLightRig} from "./lighting.js";
import {waterBounds} from "./visibility.js";
import {attachWeather} from "./weathering.js";
import {soundMap} from "./acoustics.js";
import {prepareSurfaces} from "./street-surfaces.js";
import {vertex,depthFragment,surfaceFragment} from "./streets-shader.js";
const assets=path=>new URL("assets/"+path,document.baseURI).href;
const uniforms=()=>new Float32Array(80);
// A shared R8 lattice replaces four analytic hashes per value-noise tap.
// Each octave keeps its world coordinates, cubic weights and independent scale.
// Integer coordinates wrap seamlessly. One lookup table serves all walks.
let latticeTexture,latticeUsers=0;
function acquireInk(DataTexture,wrap,linear){
 if(!latticeTexture){
  const n=2048,rows=new Uint8Array(n*n),fract=x=>x-Math.floor(x);
  for(let j=0;j<n;j++){
   const b=fract((j<n/2?j:j-n)*.103);
   for(let i=0;i<n;i++){
    const x=i<n/2?i:i-n,a=fract(x*.1031),c=fract(x*.0973);
    const u=a*(b+33.33)+b*(c+33.33)+c*(a+33.33);
    rows[i+n*j]=Math.round(fract((a+b+2*u)*(c+u))*255);
   }
  }
  const RedFormat=1028;
  const tex=new DataTexture(rows,n,n,RedFormat);
  tex.magFilter=tex.minFilter=linear;tex.wrapS=tex.wrapT=wrap;tex.needsUpdate=true;
  latticeTexture=tex;
 }
 latticeUsers++;
 return latticeTexture;
}
function releaseInk(){
 if(!--latticeUsers){latticeTexture.dispose();latticeTexture=null;}
}
function lettering(entries){
 const c=document.createElement("canvas");c.width=c.height=4096;
 const ctx=c.getContext("2d");ctx.fillStyle="#fff";
 ctx.textAlign="center";ctx.textBaseline="middle";
 for(const [x,y,w,h,caption,type,vertical,weight] of entries){
  const text=[...caption],step=vertical?h/text.length:w/text.length;
  const face=type==="brush"?'"Yuji Syuku","HG行書体","KaiTi","Yu Mincho","MS Mincho","SimSun",serif':type==="sans"?'"Yu Gothic","Meiryo","Microsoft YaHei",sans-serif':'"Yu Mincho","MS Mincho","SimSun",serif';
  ctx.font=String(weight)+" "+Math.floor((vertical?w:h)*.80)+"px "+face;
  if(vertical){
   // A long vertical sign can allocate a shorter cell than its nominal font.
   // Scale the brush strokes within a single slot and keep the width intact.
   const fit=Math.min(1,step*.85/Math.floor(w*.8));
   ctx.save();ctx.translate(x+w*.5,y);ctx.scale(1,fit);
   for(let i=0;i<text.length;i++)ctx.fillText(text[i],0,step*(i+.52)/fit,w*.88);
   ctx.restore();
  }else{
   ctx.save();ctx.translate(x+w*.5,y+h*.542);
   ctx.scale((w-9)/Math.max(2,ctx.measureText(caption).width),1);
   ctx.fillText(caption,0,0);ctx.restore();
  }
 }
 return c;
}
// Eight original cutouts for Japanese garden species. The crowns, trunks and
// individual limbs are independent meshes, not part of the cutouts.
function brushAtlas(){
 const c=document.createElement("canvas"),s=512;
 c.width=2*s;c.height=4*s;
 const g=c.getContext("2d");let seed=22941;
 const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
 const U=(a,b)=>a+(b-a)*rand(),tau=2*Math.PI;
 function color(l){const v=Math.max(0,Math.min(255,l|0));g.fillStyle=g.strokeStyle="rgb("+v+","+v+","+v+")";}
 function blade(x,y,angle,len,w,curve,light){
  g.save();g.translate(x,y);g.rotate(angle);color(light);
  g.beginPath();g.moveTo(-w*.28,0);g.quadraticCurveTo(curve-w,-len*.62,curve*1.61,-len);
  g.quadraticCurveTo(curve+w,-len*.58,w*.28,0);g.fill();g.restore();
 }
 function twig(x,y,x1,y1,d,tone){
  g.lineWidth=d;color(tone);g.beginPath();g.moveTo(x,y);g.lineTo(x1,y1);g.stroke();
 }
 for(let row=0;row<4;row++)for(let col=0;col<2;col++){
  g.save();g.translate(s*col,s*row);g.beginPath();g.rect(6,6,500,500);g.clip();
  if(row===0){
   for(let j=0;j<39;j++){
    const a=U(-2.68,2.68),r=U(.2,1),x=256+Math.sin(a)*r*178,y=329-Math.cos(a)*r*221-Math.abs(Math.sin(a))*45;
    twig(250+U(-32,37),303+U(-26,39),x,y,2.47,80);
    for(let k=0;k<4;k++){
     const q=a*.41+U(-1.24,1.24),cx=x+19*Math.sin(q),cy=y-25*Math.cos(q);
     const tone=U(88,198)+44*(.52-y/500);
     twig(x,y,cx,cy,6,tone*.73);
     for(let n=0;n<64;n++)blade(cx,cy,q+U(-1.34,1.34),U(26,65),U(1.36,3.56),U(-5,5),tone+U(-38,61));
    }
   }
  }else if(row===1){
   for(let j=0;j<67;j++){
    const a=rand()*tau,r=Math.sqrt(rand())*188,x=256+Math.sin(a)*r,y=247+Math.cos(a)*r;
    const angle=Math.atan2(x-256,389-y)+U(-.43,.43);
    twig(256,409,x,y,1.8,81);
    const tone=U(72,210)+(251-y)*.101,size=U(26,56);
    for(let n=-3;n<=3;n++)blade(x,y,angle+n*.568,size*(1-.133*Math.abs(n)),size*.215,U(-4,4),tone+U(-19,35));
   }
  }else if(row===2){
   for(let j=0;j<90;j++){
    const x=U(111,402),a=(x-260)*.003+U(-.305,.305);
    blade(x,U(488,539),a,U(114,461),U(5,15),a*U(31,77),U(65,221));
   }
  }else{
   for(let j=0;j<41;j++){
    const a=rand()*tau,r=Math.sqrt(rand())*181,x=256+Math.sin(a)*r,y=250+Math.cos(a)*r;
    for(let n=0;n<5;n++)blade(x,y,a+n*tau/5,U(23,44),U(13,24),2,U(145,252));
    color(245);g.beginPath();g.arc(x,y,5,0,tau);g.fill();
   }
  }
  g.restore();
 }
 return c;
}
function inside(x,z,poly){
 let yes=false;
 for(let i=0,j=poly.length-1;i<poly.length;j=i++){
  const [x1,z1]=poly[i],[x0,z0]=poly[j];
  if((z1>z)!==(z0>z)&&x<(x0-x1)*(z-z1)/(z0-z1)+x1)yes=!yes;
 }
 return yes;
}
// Queries run several times per 4.5 cm player step. Keep a 4 m broad phase
// for long streets, then test the original oriented rectangle exactly.
function boxes(data,level=0){
 const gates=data.map(([x,z,w,h,a=0,y])=>[x,z,w*.5,h*.5,Math.cos(a),Math.sin(a),y]);
 const bins=gates.length>24?new Map():null;
 if(bins)for(const gate of gates){
  const [u,v,w,h,c,s]=gate;
  const dx=Math.abs(c*w)+Math.abs(s*h),dz=Math.abs(c*h)+Math.abs(s*w);
  for(let i=Math.floor((u-dx)/4);i<=Math.floor((u+dx)/4);i++)
   for(let j=Math.floor((v-dz)/4);j<=Math.floor((v+dz)/4);j++){
    const key=i*65536+j;
    if(!bins.has(key))bins.set(key,[]);
    bins.get(key).push(gate);
   }
 }
 return (x,z,feet)=>{
  const all=bins?bins.get(Math.floor(x/4)*65536+Math.floor(z/4)):gates;
  if(!all)return false;
  for(let i=0;i<all.length;i++){
   const g=all[i],dx=x-g[0],dz=z-g[1];
   if(level<0&&!(feet<g[6])||level>0&&!(feet>=g[6]))continue;
   if(Math.abs(g[4]*dx-g[5]*dz)<g[2]&&Math.abs(g[5]*dx+g[4]*dz)<g[3])return true;
  }
  return false;
 };
}
function walkSurface(meta){
 const block=boxes(meta.collision);
 const shapes=meta.maps.map(([base,loop,...holes])=>{
  const xx=loop.map(p=>p[0]),zz=loop.map(p=>p[1]);
  const l=Math.min(...xx),r=Math.max(...xx),a=Math.min(...zz),b=Math.max(...zz);
  return (x,z)=>(x>=l&&x<=r&&z>=a&&z<=b&&inside(x,z,loop)&&!holes.some(h=>inside(x,z,h)))?base:null;
 });
 const low=boxes(meta.lowBlocks??[],-1),high=boxes(meta.highBlocks??[],1);
 return (x,z,feet=NaN)=>{
  if(block(x,z)||low(x,z,feet)||high(x,z,feet))return null;
  for(const [type,cx,cz,s,t,h,r,a=0] of meta.curves){
   const dx=(x-cx)*Math.cos(a)-(z-cz)*Math.sin(a),dz=(z-cz)*Math.cos(a)+(x-cx)*Math.sin(a);
   if(Math.abs(dx)<=s&&Math.abs(dz)<=t){
    if(type==="arch")return h+r*(1-dx*dx/(s*s));
    if(type==="stairs"){
    const top=Math.max(0,Math.round(2*t/r[0])-1);
    return h+Math.min(top,Math.floor((t-dz)/r[0]))*r[1];
   }
    if(type==="slope")return h+r*(.5-dz/(2*t));
   }
  }
  // An overpass and a gallery can occupy the same horizontal position.
  // Follow the deck closest to the player's feet until the connecting stairs.
  let best=null;
  for(let i=shapes.length-1;i>=0;i--){
   const y=shapes[i](x,z);
   if(y===null)continue;
   if(!meta.layered||!Number.isFinite(feet))return y;
   if(best===null||Math.abs(y-feet)<Math.abs(best-feet))best=y;
  }
  return best;
 };
}
// All three atlas entries point into one walk. Navigation and the sky use the
// district's coordinates, while the atlas retains each restaurant's original
// shot names. Selecting a neighbouring stop does not tear down the scene.
function marketStops(meta){
 const stops=new Map([[meta.key,meta]]);
 if(meta.key!=="omicho"||!meta.shopOrigins)return stops;
 for(const key of ["maki","hirai"]){
  const pose=meta.views[key],prefix=key+"_",views={};
  if(!pose||!meta.shopOrigins[key])throw Error("Missing market stop "+key);
  for(const [name,p] of Object.entries(meta.views))
   if(name.startsWith(prefix))views[name.slice(prefix.length)]=p;
  stops.set(key,{pose,views,fov:key==="maki"?57:59});
 }
 return stops;
}
// Only the displayed location follows the walker. A doorway does not change
// the renderer's history key or dispose geometry. Keep the outside shop
// frontage inside its nameplate, including both entries from the atlas.
function marketLocation(meta){
 if(!meta.shopOrigins)return;
 const sites=Object.entries(meta.shopOrigins).map(([key,[x,y,z,a]])=>{
  const edge=meta.wood.find(b=>Math.hypot(x-b[0],z-b[1])<.01);
  return {key,x,y,z,c:Math.cos(a),s:Math.sin(a),w:edge[2]/2,d:edge[3]/2};
 });
 return (x,z,y)=>{
  for(const site of sites){
   if(Math.abs(y-site.y)>.38)continue;
   const u=x-site.x,v=z-site.z;
   const across=site.c*u-site.s*v,along=site.s*u+site.c*v;
   if(Math.abs(across)<site.w+.49&&along>-site.d-.1&&along<site.d+4.17)return site.key;
  }
  return meta.key;
 };
}
export function createWalk({fastDraw=false,campusPrecipitation,Ar,se,X,Nt,$n,Uo,Ft:Mesh,hn,bn,un,qt:Geometry,Jt:Attribute,zi,De,xs,$i,pe,Vn,No,Ze,Ve,Pi,oe,zo,en,Bn},destination){
 const id=destination==="maki"||destination==="hirai"?"omicho":destination;
 let stops,location,active=destination;
 function selectStop(key){
  if(!stops?.has(key))return false;
  active=key;
  return true;
 }
 const tiles=waterBounds(),viewProjection=new Nt();
 const scene=new $n(),materials=new Map(),textures=[],meshes=[],water=[];
 scene.name="Kanazawa / "+id;scene.userData.localLighting=true;
 const shadow=new un(4096,4096,{depthTexture:new xs(4096,4096,$i)});
 const surface=new un(2,2,{type:Vn,depthTexture:new xs(2,2,$i),minFilter:pe,magFilter:pe});
 const mirror=new un(2,2,{type:Vn,minFilter:pe,magFilter:pe});
 const sun=new X(),lightMatrix=new Nt(),waterVP=new Nt(),target=new X(),reflected=oe.clone();
 const sceneMode={kenrokuen:1,station:2,kazuemachi:3,higashi:4,omicho:5}[id]??6;
 const shared={...climate.uniforms,sun:se(sun),dusk:se(0),night:se(0),dawn:se(0),clock:se(0),relief:se(shadow.depthTexture),
  lightMatrix:se(lightMatrix),waterVP:se(waterVP),reflector:se(null),bark:se(null),lettering:se(null),foliage:se(null),sprays:se(null),
  brushes:se(null),jets:se(null),lampPos:se(uniforms()),lampInk:se(uniforms()),reflectPass:se(0),waterY:se(0),shadowSize:se(1),localMist:se(.0035),
  roomMin:se(new Float32Array(32)),roomMax:se(new Float32Array(32)),roomCount:se(0),
  inkNoise:se(acquireInk(hn,Bn,pe)),roomLight:se(new X(1,.94,.87)),sceneMode:se(sceneMode),waterTint:se(new X(.104,.318,.254))};

 // Only these walks have opaque procedural motion. Depth, mirror and
 // ordinary browser passes leave motionFrame.w at zero.
 const tracked=["tedori","aquarium","karakuri","ohno","masuho"].includes(id);
 shared.motionFrame=se(new Float32Array(4));
 shared.motionClip=se(new Nt());
 const rays=se(new Nt()),eye=se(new Nt());
 attachWeather(scene,shared);
 const skyMat=Ar(common+`
  uniform mat4 rays,eye;
  void main(){
   vec3 d=normalize(mat3(eye)*(rays*vec4(2.*st-1.,1.,1.)).xyz);
   o=vec4(sky(d),1.);
  }
 `,{...shared,rays,eye});
 const skyMesh=new Mesh(new bn(2,2),skyMat);skyMesh.renderOrder=-1000;skyMesh.frustumCulled=false;skyMesh.userData.noShadow=true;scene.add(skyMesh);
 const post=new $n(),quad=new Uo();
 const finalMat=Ar(`
  uniform highp sampler2D beauty;
  uniform vec4 motionFrame;
  uniform float dusk,night;
  void main(){
    vec2 pixel=1./vec2(textureSize(beauty,0));
    vec3 c=texture(beauty,st).rgb;
    vec3 glow=vec3(0.);
    vec3 soft=vec3(0.);
    for(int i=0;i<8;i++){
      float t=float(i)+.5;
      vec2 p=vec2(sin(t*2.4),cos(t*2.4))*pixel;
      glow+=max(vec3(0.),textureLod(beauty,st+p*(1.+t*1.49),0.).rgb-vec3(.84-.26*night));
      soft+=textureLod(beauty,st+p*.68,0.).rgb;
    }
    c=mix(c,soft*.125,.43)+glow*(.026+.016*night);
    c*=1.015-.122*dot(st-.5,st-.5);
    c=mix(c,vec3(1.)-.154*exp(-(c-.846)*5.8),smoothstep(.81,.97,c));
    float a=1.;
    if(motionFrame.w>.5){
      float tag=texelFetch(beauty,ivec2(gl_FragCoord.xy),0).a;
      if(tag<0.)a=float(132u+(packHalf2x16(vec2(-tag,0.))-1024u)/246u)/255.;
      if(tag>=2.)a=float(9u+(packHalf2x16(vec2(tag,0.))-16384u)/123u)/255.;
    }
    o=vec4(c,a);
  }
 `,{beauty:se(surface.texture),motionFrame:shared.motionFrame,dusk:shared.dusk,night:shared.night});
 const screen=new Mesh(new bn(2,2),finalMat);screen.frustumCulled=false;post.add(screen);

 let rideShadow=-1,meta,lightCam,time="day",floorAt,covered,dirty=true,lost=-1,winter=false,freed=false;
 function material(group,moving){
  const key=moving?group+"-motion":group;
  if(materials.has(key))return materials.get(key);
  const defines=group==="water"?{WATER_SURFACE:1}:group==="flora"?{FLORA:1}:group==="cloth"?{NOREN:1}:{};
  const layer=group==="print"?2:group==="branches"||group==="willow"?1:group==="cloth"?3:0;
  const options={glslVersion:No,side:Ze,defines,vertexShader:vertex,uniforms:{...shared,inkLayer:se(layer)}};
  if(group==="tedoriMotion")defines.RIDE=1;
  const clear=group==="glass"||group==="mist";
  const mat=new De({...options,defines:moving?{...defines,TRACK_MOTION:1}:defines,fragmentShader:surfaceFragment,transparent:clear,depthWrite:!clear});
  mat.forceSinglePass=true;
  if(!["water","glass","glow","print","mist"].includes(group)){
   mat.userData.depth=new De({...options,fragmentShader:depthFragment});
  }
  materials.set(key,mat);
  return mat;
 }
 function unpack(packet){
  meta=packet.meta;
  prepareSurfaces(packet,shared,textures,hn,pe,se);
  stops=marketStops(meta);
  location=marketLocation(meta);
  if(!selectStop(destination))throw Error("Unknown walk entry "+destination);
  installMeshes(packet,Geometry,Attribute,(g,group)=>{
   let moving=group==="tedoriMotion"||(id==="aquarium"&&group==="glow");
   if(tracked&&group==="solid"&&!g.userData.runs){
    // Non-rigid ranges stay separate in the packet. Limit the heavier
    // shader to chunks containing clockwork, fishing floats or turbine blades.
    const ink=g.attributes.ink.array;
    for(let i=3;i<ink.length;i+=4){
     const k=ink[i];
     if((k>=112&&k<=116)||k===118){moving=true;break;}
    }
   }
   const mesh=new Mesh(g,material(group,moving));
   mesh.name=id+" / "+group;
   mesh.userData.group=group;
   mesh.userData.noShadow=["water","flora","willow","mist","glass","print","cloth","winter","glow","far"].includes(group);
   if(group==="water"){water.push(mesh);tiles.mesh(g);}
   if(group==="glass")mesh.renderOrder=3;
   if(group==="mist")mesh.renderOrder=2;
   if(group==="glass"&&(sceneMode===2||sceneMode===5))mesh.userData.rainRoof=true;
   if(id==="aquarium"&&group==="glow")g.boundingSphere.radius+=21;
   if(group==="tedoriMotion")mesh.frustumCulled=false;
   if(group==="flora"||group==="cloth")g.boundingSphere.radius+=.42;
   meshes.push(mesh);scene.add(mesh);
  });
 }
 function texture(key,tile,repeat=false){
  const t=tile instanceof HTMLCanvasElement?new zo(tile):new en(tile);
  textures.push(t);
  if(repeat)t.wrapS=t.wrapT=Bn;
  t.anisotropy=key==="lettering"?12:4;
  t.flipY=false;t.needsUpdate=true;
  shared[key].value=t;
 }
 async function load(){
  const fetchMesh=async()=>{
   const data=await readAsset(assets("kanazawa/"+id+".bin"),"walk",id,fastDraw);
   if(!freed)unpack(data);
  };
  await Promise.all([fetchMesh(),...[["bark","bark.c695b8390e"],["foliage","leafmass.11bc6dfbdd"],["sprays","leafspray.2015d28267"]].map(async ([key,path])=>{
   const image=new Image();image.src=assets(path+".webp");await image.decode();
   if(!freed)texture(key,image,key==="bark");
  })]);
  if(freed)return;
  if(meta.signs.length)texture("lettering",lettering(meta.signs));
  if(materials.has("flora"))texture("brushes",brushAtlas());
  const rooms=meta.interiors??[];
  if(rooms.length>8)throw Error("Too many room volumes "+id);
  shared.roomCount.value=rooms.length;
  rooms.forEach(([x0,y0,z0,x1,y1,z1],j)=>{
   shared.roomMin.value.set([x0,y0,z0,0],4*j);
   shared.roomMax.value.set([x1,y1,z1,0],4*j);
  });
  if(meta.ambience)shared.roomLight.value.set(...meta.ambience);
  shared.waterY.value=meta.water??0;
  if(meta.waterTint)shared.waterTint.value.set(...meta.waterTint);
  shared.localMist.value=meta.mist??.0035;
  const half=meta.shadow[2];
  lightCam=new zi(-half,half,half,-half,.1,half*6);
  shared.shadowSize.value=lightCam.far-lightCam.near;
  floorAt=walkSurface(meta);const allFloors=boxes(meta.roofs);
  const lowRoofs=boxes(meta.lowRoofs??[],-1);
  covered=(x,z,feet)=>allFloors(x,z)||lowRoofs(x,z,feet);
  const wood=boxes(meta.wood??[]);
  scene.userData.lightRig=makeLightRig(meta.lights);
  scene.userData.lightingUniforms=shared;
  scene.userData.sounds=soundMap(id,meta,wood,covered);
  changeTime(meta.sun);
  // Queue all programs together. KHR_parallel_shader_compile lets the page
  // continue to receive input while the driver builds its first cached variant.
  if(Ve.compileAsync&&Ve.extensions.has("KHR_parallel_shader_compile")){
   const old=Ve.getRenderTarget();
   let preparing;
   try{Ve.setRenderTarget(surface);preparing=Ve.compileAsync(scene,oe);}
   finally{Ve.setRenderTarget(old);}
   await preparing;
  }
 }
 let display,stamp="";
 function hourDisplay(){
  if(!materials.has("clock"))return;
  const now=new Date(),clock=now.getSeconds()%20<10;
  const message=clock?String(now.getHours()).padStart(2,"0")+":"+String(now.getMinutes()).padStart(2,"0"):"ようこそ金沢へ";
  if(message===stamp)return;
  if(!display){
   display=document.createElement("canvas");display.width=140;display.height=26;
   texture("jets",display);
  }
  const ctx=display.getContext("2d");
  ctx.clearRect(0,0,140,26);ctx.fillStyle="#fff";
  ctx.font=clock?'bold 27px Consolas,monospace':'bold 20px "Yu Gothic","Microsoft YaHei",sans-serif';
  ctx.textAlign="center";ctx.textBaseline="middle";ctx.fillText(message,70,clock?14:13.7,135);
  shared.jets.value.needsUpdate=true;stamp=message;
 }
 function changeTime(name){
  time=name;
  const vector=meta.suns?.[name]??{morning:[-.52,.235,.828],day:[-.575,.748,.385],dusk:[.424,.19,-.901],night:[.31,.39,-.865]}[name];
  sun.set(...vector).normalize();dirty=true;
  shared.dawn.value=+(name==="morning");shared.night.value=+(name==="night");shared.dusk.value=+(name==="dusk");
 }
 function cast(){
  const [x,z,h]=meta.shadow;
  lightCam.position.copy(sun).multiplyScalar(h*2.97).add(target.set(x,1,z));
  lightCam.lookAt(x,1,z);lightCam.updateMatrixWorld();
  lightMatrix.multiplyMatrices(lightCam.projectionMatrix,lightCam.matrixWorldInverse);
  const before=scene.children.map(m=>[m,m.visible,m.material]);
  try{
   for(const [m,on,mat] of before){
    m.visible=!!(on&&mat?.userData.depth);
    if(m.visible)m.material=mat.userData.depth;
   }
   Ve.setRenderTarget(shadow);Ve.clear();Ve.render(scene,lightCam);dirty=false;
  }finally{
   for(const [m,on,mat] of before){m.visible=on;m.material=mat;}
  }
 }
 let lastLights=-1;
 function lights(){
  const rig=scene.userData.lightRig;
  if(!rig.count)return;
  oe.getWorldDirection(target);
  const picked=rig.choose(oe.position,target);
  if(rig.revision===lastLights)return;
  lastLights=rig.revision;
  shared.lampPos.value.fill(0);shared.lampInk.value.fill(0);
  for(let j=0;j<picked.length;j++){
   const [x,y,z,r,a,b,c]=picked[j].paint;
   const p=shared.lampPos.value,q=shared.lampInk.value,k=4*j;
   p[k]=x;p[k+1]=y;p[k+2]=z;p[k+3]=1/(r*r);
   q[k]=a;q[k+1]=b;q[k+2]=c;q[k+3]=1;
  }
 }
 function skyCamera(cam){
  rays.value.copy(cam.projectionMatrixInverse);eye.value.copy(cam.matrixWorld);
 }
 function reflect(w,h){
  mirror.setSize(Math.ceil(w*.768),Math.ceil(h*.768));
  reflected.copy(oe,false);
  // A slightly wider mirror keeps disturbed rays away from the screen edge.
  // Preserve the original projection (including the active DLSS offset).
  const margin=id==="masuho"?.931:.970;
  reflected.projectionMatrix.elements[0]*=margin;
  reflected.projectionMatrix.elements[5]*=margin;
  reflected.projectionMatrixInverse.copy(reflected.projectionMatrix).invert();
  reflected.position.y=meta.water*2-oe.position.y;
  oe.getWorldDirection(target);target.y=-target.y;
  target.add(reflected.position);
  reflected.up.set(0,-1,0);reflected.lookAt(target);reflected.updateMatrixWorld(true);
  waterVP.multiplyMatrices(reflected.projectionMatrix,reflected.matrixWorldInverse);
  skyCamera(reflected);
  shared.reflectPass.value=1;shared.reflector.value=null;
  for(const m of water)m.visible=false;
  try{
   Ve.setRenderTarget(mirror);Ve.clear();Ve.render(scene,reflected);
  }finally{
   shared.reflectPass.value=0;shared.reflector.value=mirror.texture;
   for(const m of water)m.visible=true;
  }
 }
 function render(native){
  const prev=Ve.getRenderTarget(),auto=Ve.autoClear;
  try{
   Ve.autoClear=false;
   const leaf=Math.round(shared.wxLand.value[2]*8),cold=shared.wxSeason.value[3]>.48;
   if(leaf!==lost||cold!==winter){
    for(const mesh of meshes)if(mesh.userData.group==="winter")mesh.visible=cold;
    lost=leaf;winter=cold;dirty=true;
   }
   const w=Pi.width,h=Pi.height;
   shared.clock.value=performance.now()*.0001;
   surface.setSize(w,h);oe.updateMatrixWorld(true);lights();hourDisplay();
   // Keep the 4096px sunlight pass centred on long walks and riverbanks.
   // Snap by whole cells and keep a dead band so light never crawls at rest.
   if(meta.followShadow){
    const c=meta.shadow, span=c[2]*.35;
    const {x,z}=oe.position;
    if(Math.max(Math.abs(c[0]-x),Math.abs(c[1]-z))>span*1.36){
     c[0]=span*Math.round(x/span);c[1]=span*Math.round(z/span);dirty=true;
    }
   }
   // Only animated rides require a moving depth pass. Cache the rest.
   if(id==="tedori"&&time!=="night"&&Math.abs(shared.wxLand.value[3]-rideShadow)>.094){
    dirty=true;rideShadow=shared.wxLand.value[3];
   }
   if(dirty)cast();
   // Don't render a full reflected city when the river is behind the eye.
   const visibleWater=water.length&&tiles.visible(viewProjection.multiplyMatrices(oe.projectionMatrix,oe.matrixWorldInverse));
   scene.userData.surfaceMotion=(!!visibleWater&&id!=="ice")||id==="tedori"||id==="aquarium"||id==="karakuri"||id==="ohno"||id==="masuho";
   if(visibleWater)reflect(w,h);
   skyCamera(oe);
   Ve.setRenderTarget(surface);Ve.clear();
   if(tracked)native?.motion?.(scene,shared,materials);
   campusPrecipitation(Ve,scene,oe,"park");
   native?.record(scene,surface.depthTexture,surface.texture);
   Ve.setRenderTarget(null);Ve.clear();Ve.render(post,quad);
  }finally{shared.motionFrame.value[3]=0;Ve.autoClear=auto;Ve.setRenderTarget(prev);}
 }
 function withSun(U,fn){
  const {uSunDir,uDusk,uDawn,uNight}=U;
  const before=[uSunDir.value,uDusk.value,uDawn.value,uNight.value];
  try{
   uSunDir.value=sun;uDusk.value=shared.dusk.value;uDawn.value=shared.dawn.value;uNight.value=shared.night.value;
   return fn();
  }finally{[uSunDir.value,uDusk.value,uDawn.value,uNight.value]=before;}
 }
 function dispose(){
  if(freed)return;
  freed=true;releaseInk();
  for(const m of [...meshes,skyMesh,screen])m.geometry.dispose();
  for(const mat of [...materials.values(),skyMat,finalMat]){
   mat.userData.depth?.dispose();mat.dispose();
  }
  for(const t of textures)t.dispose();
  shadow.dispose();surface.dispose();mirror.dispose();
 }
 return {get id(){return active},get location(){return location},selectStop,load,render,withSun,floor:(x,z,feet)=>floorAt(x,z,feet),roof:(x,z,feet)=>covered(x,z,feet),dispose,scene,changeTime,
  get time(){return time},get pose(){return stops.get(active).pose},get fov(){return stops.get(active).fov},get far(){return meta.far},
  get north(){return meta.north??0},get views(){return stops.get(active).views}};
}
