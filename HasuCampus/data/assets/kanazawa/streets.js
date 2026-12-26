// Each walk owns its own geometry, shadows, water, floor, acoustic anchors and camera.
// The asset stream is local, metres, little endian. See studio.py for the exporter.
import {climate} from "../climate.js";
import {common} from "./park.js";
import {vertex,depthFragment,surfaceFragment} from "./streets-shader.js";
const assets=path=>new URL("assets/"+path,document.baseURI).href;
const uniforms=()=>new Float32Array(80);
let half;
function halfFloats(){
 if(!half){
  half=new Float32Array(65536);
  for(let i=0;i<65536;i++){
   const e=(i>>10)&31,m=i&1023;
   half[i]=(i>>15?-1:1)*(e?Math.pow(2,e-15)*(1+m/1024):m/16777216);
  }
 }
 return half;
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
function boxes(data){
 const gates=data.map(([x,z,w,h,a=0])=>[x,z,w*.5,h*.5,Math.cos(a),Math.sin(a)]);
 return (x,z)=>gates.some(([u,v,w,h,c,s])=>Math.abs(c*(x-u)-s*(z-v))<w&&Math.abs(s*(x-u)+c*(z-v))<h);
}
function walkSurface(meta){
 const block=boxes(meta.collision);
 const shapes=meta.maps.map(([base,loop,...holes])=>{
  const xx=loop.map(p=>p[0]),zz=loop.map(p=>p[1]);
  const l=Math.min(...xx),r=Math.max(...xx),a=Math.min(...zz),b=Math.max(...zz);
  return (x,z)=>(x>=l&&x<=r&&z>=a&&z<=b&&inside(x,z,loop)&&!holes.some(h=>inside(x,z,h)))?base:null;
 });
 return (x,z)=>{
  if(block(x,z))return null;
  for(const [type,cx,cz,s,t,h,r,a=0] of meta.curves){
   const dx=(x-cx)*Math.cos(a)-(z-cz)*Math.sin(a),dz=(z-cz)*Math.cos(a)+(x-cx)*Math.sin(a);
   if(Math.abs(dx)<=s&&Math.abs(dz)<=t){
    if(type==="arch")return h+r*(1-dx*dx/(s*s));
    if(type==="stairs")return h+Math.floor((t-dz)/r[0])*r[1];
    if(type==="slope")return h+r*(.5-dz/(2*t));
   }
  }
  for(let i=shapes.length-1;i>=0;i--){
   const y=shapes[i](x,z);
   if(y!==null)return y;
  }
  return null;
 };
}
export function createWalk({campusPrecipitation,Ar,se,X,Nt,$n,Uo,Ft:Mesh,bn,un,qt:Geometry,Jt:Attribute,zi,De,xs,$i,pe,Vn,No,Ze,Ve,Pi,oe,zo,en,Bn},id){
 const scene=new $n(),materials=new Map(),textures=[],meshes=[],water=[];
 scene.name="Kanazawa / "+id;scene.userData.localLighting=true;
 const shadow=new un(4096,4096,{depthTexture:new xs(4096,4096,$i)});
 const surface=new un(2,2,{type:Vn,depthTexture:new xs(2,2,$i),minFilter:pe,magFilter:pe});
 const mirror=new un(2,2,{type:Vn,minFilter:pe,magFilter:pe});
 const sun=new X(),lightMatrix=new Nt(),waterVP=new Nt(),target=new X(),reflected=oe.clone();
 const sceneMode={kenrokuen:1,station:2,kazuemachi:3,higashi:4,omicho:5}[id];
 const shared={...climate.uniforms,sun:se(sun),dusk:se(0),night:se(0),dawn:se(0),clock:se(0),relief:se(shadow.depthTexture),
  lightMatrix:se(lightMatrix),waterVP:se(waterVP),reflector:se(null),bark:se(null),lettering:se(null),foliage:se(null),sprays:se(null),
  brushes:se(null),jets:se(null),lampPos:se(uniforms()),lampInk:se(uniforms()),reflectPass:se(0),waterY:se(0),shadowSize:se(1),localMist:se(.0035),
  sceneMode:se(sceneMode),waterTint:se(new X(.104,.318,.254))};

 const rays=se(new Nt()),eye=se(new Nt());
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
  uniform sampler2D beauty;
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
    o=vec4(c,1.);
  }
 `,{beauty:se(surface.texture),dusk:shared.dusk,night:shared.night});
 const screen=new Mesh(new bn(2,2),finalMat);screen.frustumCulled=false;post.add(screen);

 let meta,lightCam,time="day",floorAt,covered,dirty=true,lost=-1,winter=false,freed=false;
 function material(group){
  if(materials.has(group))return materials.get(group);
  const defines={},key={flora:"FLORA",water:"WATER_SURFACE",print:"PRINT",branches:"WOODLAND",willow:"WOODLAND",cloth:"CLOTH_MESH"}[group];
  if(key)defines[key]=1;
  const options={glslVersion:No,side:Ze,defines,vertexShader:vertex,uniforms:shared};
  const clear=group==="glass"||group==="mist";
  const mat=new De({...options,fragmentShader:surfaceFragment,transparent:clear,depthWrite:!clear});
  mat.forceSinglePass=true;
  if(!["water","glass","glow","print","mist"].includes(group)){
   mat.userData.depth=new De({...options,fragmentShader:depthFragment});
  }
  materials.set(group,mat);
  return mat;
 }
 function unpack(bytes){
  const size=new DataView(bytes).getUint32(0,true);
  meta=JSON.parse(new TextDecoder().decode(new Uint8Array(bytes,4,size)));
  if(meta.key!==id)throw Error("Invalid walk "+id);
  let offset=4+size;
  const half=halfFloats();
  for(const [group,n,count,lo,hi,seams=0] of meta.chunks){
   const g=new Geometry();
   function decode(name,T,U,width,normalized,read){
    const data=new T(bytes,offset,n*width),interleaved=new U(n*width);offset+=data.byteLength;
    for(let k=0;k<width;k++)for(let j=0;j<n;j++){
     const v=data[n*k+j];interleaved[j*width+k]=read?read(v,k):v;
    }
    g.setAttribute(name,new Attribute(interleaved,width,normalized));
   }
   decode("position",Uint16Array,Float32Array,3,false,(v,k)=>lo[k]+v*(hi[k]-lo[k])/65535);
   decode("uv",Uint16Array,Float32Array,2,false,group==="print"?v=>v/65535:v=>half[v]);
   decode("normal",Int8Array,Int8Array,3,true);
   decode("ink",Uint8Array,Uint8Array,4,true);
   decode("detail",Uint8Array,Uint8Array,2,true);
   offset=(offset+3)&~3;
   const T=n<=65535?Uint16Array:Uint32Array;
   g.setIndex(new Attribute(new T(bytes,offset,count).slice(),1));
   offset=(offset+count*T.BYTES_PER_ELEMENT+3)&~3;
   // Border vertices use their common float32 position, independent of
   // each tile's local 16-bit grid. The normals and UVs stay independent.
   if(seams){
    if(seams<0||seams>n||offset+seams*16>bytes.byteLength)throw Error("Invalid seam table "+id);
    const indices=new Uint32Array(bytes,offset,seams);
    const exact=new Float32Array(bytes,offset+seams*4,seams*3);
    const position=g.getAttribute("position").array;
    for(let j=0;j<seams;j++){
     const v=indices[j];
     if(v>=n)throw Error("Invalid seam index "+id);
     position[3*v]=exact[j];position[3*v+1]=exact[seams+j];position[3*v+2]=exact[2*seams+j];
    }
    offset+=seams*16;
   }
   const mesh=new Mesh(g,material(group));
   mesh.name=id+" / "+group;
   mesh.userData.group=group;
   mesh.userData.noShadow=["water","flora","willow","mist","glass","print","cloth","winter","glow","far"].includes(group);
   if(group==="water")water.push(mesh);
   if(group==="glass")mesh.renderOrder=3;
   if(group==="mist")mesh.renderOrder=2;
   if(group==="glass"&&sceneMode===2)mesh.userData.rainRoof=true;
   g.computeBoundingSphere();
   if(group==="flora"||group==="cloth")g.boundingSphere.radius+=.42;
   meshes.push(mesh);scene.add(mesh);
  }
  if(offset!==bytes.byteLength)throw Error("Incomplete walk "+id);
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
   const res=await fetch(assets("kanazawa/"+id+".bin"));
   if(!res.ok)throw Error(id+" "+res.status);
   const data=await new Response(res.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
   if(!freed)unpack(data);
  };
  await Promise.all([fetchMesh(),...[["bark","bark.c695b8390e"],["foliage","leafmass.11bc6dfbdd"],["sprays","leafspray.2015d28267"]].map(async ([key,path])=>{
   const image=new Image();image.src=assets(path+".webp");await image.decode();
   if(!freed)texture(key,image,key==="bark");
  })]);
  if(freed)return;
  if(meta.signs.length)texture("lettering",lettering(meta.signs));
  if(materials.has("flora"))texture("brushes",brushAtlas());
  shared.waterY.value=meta.water??0;
  if(meta.waterTint)shared.waterTint.value.set(...meta.waterTint);
  shared.localMist.value=meta.mist??.0035;
  const half=meta.shadow[2];
  lightCam=new zi(-half,half,half,-half,.1,half*6);
  shared.shadowSize.value=lightCam.far-lightCam.near;
  floorAt=walkSurface(meta);covered=boxes(meta.roofs);
  const wood=boxes(meta.wood??[]);
  scene.userData.sounds={...meta.sounds,surface:(x,z)=>wood(x,z)?64:id==="kenrokuen"&&Math.abs(z)>.77?48:40};
  changeTime(meta.sun);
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
 function lights(){
  if(!meta.lights.length||!(shared.night.value||shared.dusk.value||sceneMode===5||sceneMode===4))return;
  const position=oe.position;
  oe.getWorldDirection(target);
  const dist=([x,y,z,r])=>{
   const dx=x-position.x,dy=y-position.y,dz=z-position.z;
   const u=dx*target.x+dz*target.z+dy*target.y;
   return (dx*dx+dy*dy+dz*dz-Math.max(0,u)**2*.61)/(r*2.8);
  };
  const light=meta.lights.slice().sort((a,b)=>dist(a)-dist(b)).slice(0,20);
  for(let j=0;j<light.length;j++){
   const [x,y,z,r,a,b,c]=light[j];
   shared.lampPos.value.set([x,y,z,1/(r*r)],j*4);shared.lampInk.value.set([a,b,c,1],j*4);
  }
 }
 function skyCamera(cam){
  rays.value.copy(cam.projectionMatrixInverse);eye.value.copy(cam.matrixWorld);
 }
 function reflect(w,h){
  mirror.setSize(Math.ceil(w*.768),Math.ceil(h*.768));
  reflected.copy(oe,false);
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
   if(dirty)cast();
   if(water.length)reflect(w,h);
   skyCamera(oe);
   Ve.setRenderTarget(surface);Ve.clear();campusPrecipitation(Ve,scene,oe,"park");
   native?.record(scene,surface.depthTexture,null);
   Ve.setRenderTarget(null);Ve.clear();Ve.render(post,quad);
  }finally{Ve.autoClear=auto;Ve.setRenderTarget(prev);}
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
  freed=true;
  for(const m of [...meshes,skyMesh,screen])m.geometry.dispose();
  for(const mat of [...materials.values(),skyMat,finalMat]){
   mat.userData.depth?.dispose();mat.dispose();
  }
  for(const t of textures)t.dispose();
  shadow.dispose();surface.dispose();mirror.dispose();
 }
 return {id,load,render,withSun,floor:(x,z)=>floorAt(x,z),roof:(x,z)=>covered(x,z),dispose,scene,changeTime,
  get time(){return time},get pose(){return meta.pose},get fov(){return meta.fov},get far(){return meta.far},
  get north(){return meta.north??0},get views(){return meta.views}};
}
