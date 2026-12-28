import {makeSoundscape} from "./soundscape.js";
import {lotusBeds,linen} from "./summer.js";
const uni=value=>({value}),clamp=x=>Math.max(0,Math.min(1,x));
const wind=new Float32Array(4),extent=new Float32Array(4);
export const outdoorUniforms={wxWind:uni(wind),wxSoles:uni(null),wxExtent:uni(extent)};
export const outdoorShader=`
uniform vec4 wxWind,wxExtent;
uniform sampler2D wxSoles;
float wxPrint(vec3 p){
 if(wxExtent.w<.5||abs(p.y-wxExtent.z)>4.)return 0.;
 vec2 uv=(p.xz-wxExtent.xy)/12.+.5;
 if(any(greaterThan(abs(uv-.5),vec2(.499))))return 0.;
 vec4 mark=texture(wxSoles,uv);
 float d=abs((mark.b-.5)*10.-(p.y-wxExtent.z));
 return (mark.r*1.09-mark.g*.39)*(1.-smoothstep(.115,.21,d));
}
`;
// A rolling field of prints in metres. Each sole has a separate instep, heel,
// tread and raised lip. Height rejection keeps a print on the correct storey.
function trail(DataTex,linear){
 const n=1024,data=new Uint8Array(n*n*4),tex=new DataTex(data,n,n);
 tex.minFilter=tex.magFilter=linear;tex.needsUpdate=true;outdoorUniforms.wxSoles.value=tex;
 const steps=[],changed=new Set();let last=-1;
 function clear(){steps.length=0;extent[3]=0;last=-1}
 function stamp(x,y,z,dx,dz,side,time){
   steps.push({x:x-.099*dz*side,y,z:z+.099*dx*side,dx,dz,side,time});
   if(steps.length>80)steps.shift();last=-1;
 }
 function update(p,t,cover,snow){
   if(!steps.length)return;
   const duration=49-snow*31;
   if(cover<.135){clear();return}
   if(last>=0&&t-last<.68&&Math.abs(p.x-extent[0])<3.6&&Math.abs(p.z-extent[1])<3.6)return;
   last=t;extent.set([Math.round(p.x),Math.round(p.z),Math.round(p.y),1]);
   for(const i of changed)data[i]=data[i+1]=data[i+2]=0;changed.clear();
   while(steps.length&&t-steps[0].time>duration)steps.shift();
   if(!steps.length){clear();return}
   for(const s of steps){
    const strength=clamp((duration-t+s.time)/duration*1.68);
    const cx=(s.x-extent[0])/12*n+n/2-.5,cy=(s.z-extent[1])/12*n+n/2-.5;
    const h=Math.round(255*(.5+.1*(s.y-extent[2])));
    if(h<0||h>255)continue;
    for(let j=Math.max(0,Math.floor(cy-14));j<=Math.min(n-1,cy+14);j++)
     for(let i=Math.max(0,Math.floor(cx-14));i<=Math.min(n-1,cx+14);i++){
       const u=(i-cx)*12/n,v=(j-cy)*12/n;
       const y=u*s.dx+v*s.dz,x=(v*s.dx-u*s.dz)*s.side-.061*y;
       const heel=Math.hypot(x/.040,Math.max(0,Math.abs(y+.086)-.018)/.027)-1;
       const toe=Math.hypot((x+.004*Math.cos(y*36.))/.052,(y-.051)/.083)-1;
       const arch=Math.hypot((x-.015)/.028,(y+.026)/.060)-1;
       const d=Math.min(heel,toe,arch);
       if(d>.39)continue;
       const tread=Math.min(1,Math.max(0,.53+Math.sin((y+.46*Math.abs(x))*260.)*.67));
       const shadow=clamp(.57-d*5)*(.62+.26*tread+.12*Math.sin(29*y));
       const light=clamp(1-Math.abs(d-.11)*3.9)*clamp(.55-9*x*s.side);
       const k=(j*n+i)*4;
       data[k]=Math.max(data[k],Math.round(255*strength*shadow));
       data[k+1]=Math.max(data[k+1],Math.round(255*strength*light));
       data[k+2]=h;data[k+3]=255;changed.add(k);
     }
   }
   tex.needsUpdate=true;
 }
 return {clear,stamp,update,count:()=>steps.length}
}
// The same top-down depth sample controls precipitation, eave runoff and audio.
// Read it only when entering a new 8 m cell or changing the stage.
function shelter(Mesh,Geometry,Attr,Material,No,Ze,uniforms){
 const size=768,raw=new Uint8Array(size*size*4);
 const runoff=uni(0);
 const points=[],v=[],ix=[];
 const stepX=[2,-2,0,0],stepZ=[0,0,2,-2];
 let ox=0,oz=0,world=null,mask;
 const height=(i,j)=>{const a=(i+j*size)*4;return 159.9-(raw[a]*256+raw[a+1])*319.9/65535};
 function read(r,target,x,z,scene){
   world=scene.uuid;ox=x;oz=z;points.length=0;
   runoff.value=scene.userData.walkExposure?1:0;
   // This Three.js build restores the resolved framebuffer after a
   // readback. Restore the camera's actual multisample target before
   // drawing, or the next resolve overwrites this frame with the last.
   const active=r.getRenderTarget();
   try{r.readRenderTargetPixels(target,0,0,size,size,raw);}
   finally{if(active?.samples)r.setRenderTarget(active);}
   for(let j=7;j<size-7;j+=2)for(let i=7;i<size-7;i+=2){
     const h=height(i,j);
     if(h< -47||h>74)continue;
     for(let k=0;k<4;k++){
       const u=stepX[k],v=stepZ[k];
       const lower=height(i+u,j+v),drop=h-lower;
       if(drop<1.86||drop>29||Math.abs(height(i-u,j-v)-h)>.135)continue;
       if(Math.abs(height(i+u*2,j+v*2)-lower)>.64)continue;
       const px=x+(i+u+.5-384)/12,pz=z-(j+v+.5-384)/12;
       points.push([px,h,pz,lower]);break;
     }
   }
   if(!mask)mask=makeRain();
   const attr=mask.geometry.attributes.head;
   let count=0;
   const skip=Math.max(1,points.length/4096);
   for(let i=0;i<points.length&&count<4096;i+=skip){
     const p=points[Math.floor(i)];
     for(let j=0;j<4;j++)attr.setXYZW(count*4+j,...p);
     count++;
   }
   attr.needsUpdate=true;mask.geometry.setDrawRange(0,count*6);
 }
 function inspect(scene,p){
   if(scene.uuid!==world||Math.abs(p.x-ox)>31||Math.abs(p.z-oz)>31)return {};
   const roof=height(Math.floor((p.x-ox)*12+384),Math.floor((oz-p.z)*12+384))>p.y+1.94;
   let best=10,edge;
   for(const q of points){
     if(q[1]<=p.y+1.6||Math.abs(q[0]-p.x)>=best||Math.abs(q[2]-p.z)>=best)continue;
     const d=Math.hypot(q[0]-p.x,q[2]-p.z,(q[3]-p.y)*.78);
     if(d<best){best=d;edge=[q[0],Math.min(q[1],p.y+1.1),q[2]]}
   }
   return {edge,roof,dropCount:points.length};
 }
 function makeRain(){
  const g=new Geometry();
  for(let i=0;i<4096;i++){
   v.push(-1,-1,i,1,-1,i,1,1,i,-1,1,i);
   let a=i*4;ix.push(a,a+1,a+2,a,a+2,a+3)
  }
  g.setIndex(ix);g.setAttribute('head',new Attr(new Float32Array(4096*16),4));g.setAttribute('position',new Attr(new Float32Array(v),3));
  const m=new Material({glslVersion:No,side:Ze,transparent:true,depthWrite:false,forceSinglePass:true,uniforms:{...uniforms,runoff},
   vertexShader:`
    uniform vec4 wxAir,wxLand,wxWind;
    uniform float runoff;
    in vec4 head;out vec2 q;out float a;flat out float impact;
    void main(){
     float seed=fract(sin(dot(floor(head.xz*42.),vec2(54.838,4.798)))*173.6);
     float age=fract(wxLand.w*(.68+seed*.5)+seed*83.);

     float h=head.y-head.w;
     float t=age*sqrt(.205*h)*1.31;
     impact=-1.;
     if(runoff>.5){
      // The end of the same drop becomes a short fan at the gutter's foot.
      // Fall duration follows the measured eave height. No extra draw pass.
      float flight=sqrt(h/4.89);
      float period=flight+.19+(.13+.5*seed)*(1.47-wxAir.z);
      t=fract(wxLand.w/period+seed*83.)*period;
      impact=(t-flight)/.158;
      t=min(t,flight);
     }
     float drop=t*t*4.89;
     vec3 wp=head.xyz+vec3(wxWind.x,-1.,wxWind.y)*vec3(.083*t*t,drop,.083*t*t);
     q=position.xy;
     a=wxAir.z*(1.-smoothstep(9.,23.,length(wp-cameraPosition)));
     if(impact>=0.){
      float s=min(1.,impact),spread=.024+s*(.076+seed*.045);
      float arc=s*(1.-s)*.148;
      a*=.73*(1.-s)*(1.-smoothstep(.04,.38,wxLand.x));
      wp+=transpose(mat3(viewMatrix))*vec3(q.x*spread,0.,0.);
      wp.y=head.w+.008+arc+(q.y+1.)*(.012+.39*arc);
     }else{
      a*=1.-smoothstep(h-.015,h,drop);
      wp+=transpose(mat3(viewMatrix))*vec3(q.x*.009,0.,0.);
      wp.y+=q.y*(.02+t*.095);
     }
     gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);
    }`,
   fragmentShader:`in vec2 q;in float a;flat in float impact;uniform float dim;out vec4 o;
    void main(){
     float d=length(q);
     if(impact>=0.){
      vec2 p=vec2(abs(q.x)-.59,q.y+.15-.22*q.x);
      d=min(length(p*vec2(3.23,1.45)),length((q-vec2(.08,.5))*vec2(6.,2.25)));
     }
     float w=a*(1.-smoothstep(.06,1.,d));if(w<.01)discard;
     o=vec4(vec3(.745,.865,1.)*(1.-.47*dim),w*.74);}`});
  const o=new Mesh(g,m);o.name='Water falling off eaves';o.userData.noShadow=true;o.renderOrder=900;o.frustumCulled=false;return o
 }
 return {read,inspect,get mesh(){return mask}}
}

// Exhalation is emitted from the previous mouth position. Looking away leaves
// the cloud behind. Third-person and free-flight cameras never emit from the lens.
function breath(Mesh,G,A,M,No,Ze,uniforms,X){
 const p=[],index=[];
 for(let i=0;i<24;i++){
  const b=i*4;p.push(-1,-1,i,1,-1,i,1,1,i,-1,1,i);index.push(b,b+1,b+2,b,b+2,b+3);
 }
 const geo=new G();geo.setIndex(index);geo.setAttribute('position',new A(new Float32Array(p),3));
 const material=new M({glslVersion:No,side:Ze,transparent:true,depthWrite:false,forceSinglePass:true,uniforms:{...uniforms,born:uni(new X()),aim:uni(new X()),age:uni(0)},
 vertexShader:`uniform float age;
 uniform vec3 born,aim;uniform vec4 wxWind;
 out vec3 fogUv;
 void main(){
  float i=position.z,k=fract(i*.618);
  float a=clamp(age-i*.021,0.,1.4);
  float drift=sin(i*16.8+a*1.83);
  vec3 p=born+(aim*.47+vec3(wxWind.x,.11,wxWind.y)*a*.17)*a;
  float wide=.007+.081*a;
  p+=vec3(drift,cos(13.3*i+a)+.9*a,sin(i*2.161-a))*wide*.61;
  p.y+=a*.097;
  p+=transpose(mat3(viewMatrix))*vec3(position.xy*wide*(1.+.75*k),0.);
  fogUv=vec3(position.xy,smoothstep(.08,.44,a)*(1.-smoothstep(.51,1.40,a)));
  gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
 }`,
 fragmentShader:`in vec3 fogUv;out vec4 o;uniform float dim;uniform vec4 wxSeason,wxAir;
 void main(){
   float a=(1.-smoothstep(.0,.93,length(fogUv.xy)))*fogUv.z*max(wxSeason.w,wxAir.w);
   o=vec4(vec3(.85,.93,1.)*(1.-dim*.38),a*.049);
 }`});
 const mesh=new Mesh(geo,material);mesh.frustumCulled=false;mesh.renderOrder=902;mesh.userData.noShadow=true;mesh.name='Cold breath';
 let start=-9,origin,prev,inView=false;
 const facing=new X(),up=new X(0,1,0);
 function update(v,seconds,t){
   const {camera,body:p,world,third,spectator,pause,indoor}=v;
   if(spectator||pause||indoor){prev=null;inView=false;return}
   const u=material.uniforms;
   if(prev!==world.uuid||!origin||origin.distanceTo(p)>3.4){prev=world.uuid;start=seconds;origin=new X().copy(p)}
   if(seconds>=start){
    origin.copy(p);start=seconds+3.75+.51*Math.sin(seconds*3.3);
    u.age.value=0;
    if(third){
     facing.set(Math.sin(v.face),0,Math.cos(v.face));
     u.born.value.copy(p).addScaledVector(up,Math.max(1.28,v.height-.01)).addScaledVector(facing,.125);
    }else{
     camera.getWorldDirection(facing);
     u.born.value.copy(camera.position).addScaledVector(facing,.13).addScaledVector(up,-.126);
     facing.y=Math.max(-.33,Math.min(.04,facing.y*.68));facing.normalize();
    }
    u.aim.value.copy(facing);
   }
   u.age.value+=t;inView=u.age.value<1.97;
 }
 return {update,mesh,active:()=>inView}
}
export function createOutdoors(D){
 const {campus,climate,context,X,Nt,hn,pe,Mesh,Geometry:G,Attr:A,Material:M,No,Ze}=D;
 const sound=makeSoundscape({campus,climate,context,X,Nt});
 const tracks=trail(hn,pe),uniforms={...climate.uniforms,dim:uni(0),light:uni(new X()),golden:uni(0)};
 const eaves=shelter(Mesh,G,A,M,No,Ze,uniforms),fog=breath(Mesh,G,A,M,No,Ze,uniforms,X);
 let lotus,cloth,seconds=0,dayage=0,theme='',last,forward=.0,side=1,frame=0,currentZone=null,weather={},scanned=0;
 const base=new X(),state={};
 function tick(v,dt){
  const {world,theme:name,pause,indoor,spectator,away,body:p,camera,runner}=v;
  seconds+=dt;
  if(theme!==name){dayage=0;theme=name}
  dayage+=dt;
  const {wxSeason:{value:seasons},wxAir:{value:air},wxLand:{value:soil}}=climate.uniforms;
  const rate=(.82-.36*seasons[3]+.13*seasons[0])*(1+.82*air[2]+.27*air[1]);
  const angle=.43+.68*Math.sin(seconds*.136)+.19*Math.cos(seconds*.627);
  const strength=(.75+.19*Math.sin(seconds*.74)+.18*Math.cos(seconds*.47)+.07*Math.sin(seconds*2.7))*rate;
  wind.set([Math.cos(angle)*strength,Math.sin(angle)*strength,strength,Math.min(122,dayage)]);
  const night=+(name==='night'),dawn=+(name==='morning'),dusk=+(name==='dusk');
  uniforms.dim.value=night;uniforms.golden.value=dusk+dawn*.55;uniforms.light.value.copy(v.sun);
  const zone=indoor?v.room:world.uuid;
  if(zone!==currentZone){
   currentZone=zone;last=null;tracks.clear();weather={};scanned=-1;forward=0;
  }
  if(!indoor&&(air[2]+air[3]+soil[0]>.01)&&(seconds-scanned>.14||scanned<0)){
   weather=eaves.inspect(world,p);scanned=seconds;
  }
  if(air[2]+air[3]+soil[0]<=.01)weather={};
  if(!pause&&!indoor&&!spectator){
   if(last){
    const dx=p.x-base.x,dz=p.z-base.z,d=Math.hypot(dx,dz);
    if(d>.68||Math.abs(p.y-base.y)>.46){forward=0}
    else if(d>.00004){
     forward+=d;
     const run=+(runner||d/Math.max(dt,.001)>3.47);
     if(forward>=(run?.998:.617)){
       forward=0;side=-side;
       const snow=soil[0]>.289&&!weather.roof&&!v.covered;
       if(snow)tracks.stamp(p.x,p.y,p.z,dx/d,dz/d,side,seconds);
       if(away||!v.hasStride)sound.step(snow,run,false,p);
     }
    }
   }
   last=true;base.copy(p);
  }else{last=null;forward=0}
  tracks.update(p,seconds,soil[0],air[3]);
  sound.tick({...v,night,dawn,dusk,...weather,roof:weather.roof||v.covered});
  if(seasons[3]+air[3]>.02)fog.update(v,seconds,dt);
  state.breath=seasons[3]+air[3]>.02&&fog.active()&&!spectator&&!indoor&&!v.covered;
  state.campus=world===campus&&!indoor;
  state.pond=state.campus&&seasons[1]>.007&&Math.hypot(p.x+185,p.z+94)<80;
  state.linen=state.campus&&!night&&air[2]+air[3]<.071&&seasons[3]<.317&&Math.hypot(p.x+345,p.z-240)<65;
  state.active=!pause;
  // Low-power idle scenes retain motion without constantly invalidating TAA history.
  frame+=dt;
  if(pause||document.hidden)return false;
  if(frame>=(indoor?.048:.033)){frame=0;return true}
  return false
 }
 function draw(r,scene,eye,flakes){
  const meshes=[];
  const put=m=>{if(m){scene.add(m);meshes.push(m)}};
  if(state.active){
   if(state.pond)put(lotus??=lotusBeds(D,uniforms));
   if(state.linen)put(cloth??=linen(D,uniforms));
   if(climate.uniforms.wxAir.value[2]>.01&&flakes)put(eaves.mesh);
   if(state.breath)put(fog.mesh);
  }
  put(flakes);
  try{return r.render(scene,eye)}
  finally{for(const m of meshes)scene.remove(m)}
 }
 return {draw,tick,record:eaves.read,
  crunch(run){return climate.uniforms.wxLand.value[0]>.289&&state.campus&&!weather.roof&&sound.step(true,run,true)},
  sound,info:()=>({...weather,...state,tracks:tracks.count(),wind:Array.from(wind),audio:sound.info()})};
}
