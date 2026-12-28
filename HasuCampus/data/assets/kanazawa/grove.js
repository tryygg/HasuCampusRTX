import {motion} from "./walk-motion.js";
// Miharashidai. The planting groups share the campus light and palette presets.
// Geometry is authored in RTX/src/kanazawa/grove.py. Y up, one unit = 1 m.
const vertex=`
in vec4 ink;
in vec2 growth;
uniform vec4 wxLand,wxWind;
out vec4 pigment;
out vec3 P,N;
out vec2 tex,detail;
#ifdef TRACK_MOTION
uniform vec4 motionFrame,motionWind;
out vec4 priorPart;
#endif
vec3 swayingPlant(float t,vec3 wind,float snow){
 vec3 p=position;
 // Bend low woody forks only slightly, then flutter at the tips. Wind speed
 // and direction are the field driving the campus trees and weather.
 float phase=dot(p.xz,vec2(.39,.215))+.12*p.y;
 float wave=sin(phase-1.38*t)+.44*sin(2.07*phase-2.14*t+.57*p.y);
 float flex=growth.x;
 #if defined(SPRIG)
   float bend=.027+.045*wave+.009*sin(phase*7.1+p.y*3.55-3.11*t);
 #elif defined(SWARD)
   float bend=.021+.049*wave+.022*sin(phase*6.35-2.06*t);
   p.y-=min(.05,snow*flex*.16);
 #else
   float bend=.018+.024*wave;
 #endif
 p.xz+=wind.xy*bend*flex;
 p.y+=.011*wind.z*flex*cos(phase*2.7-1.97*t);
 return p;
}
void main(){
 vec3 p=swayingPlant(wxLand.w,wxWind.xyz,wxLand.x);
 #ifdef TRACK_MOTION
 priorPart=vec4(p,0.);
 vec3 offset=p-cameraPosition;
 if(motionFrame.w>.5&&growth.x>.001&&dot(offset,offset)<2500.){
  priorPart=vec4(swayingPlant(motionFrame.z,motionWind.xyz,motionWind.w),1.);
 }
 #endif
 P=p;N=normal;tex=uv;detail=growth;pigment=ink;
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
}`;
const varyings=`
in vec3 P,N;
in vec4 pigment;
in vec2 tex,detail;
#ifdef SPRIG
 uniform sampler2D leafMass,leafSpray;
 float sprayRim;
 float sampleLeaves(float dist,int species){
   float lod=smoothstep(15.,37.,dist);
   vec2 dx=dFdx(tex),dy=dFdy(tex);
   vec4 t=lod<=0.?textureGrad(leafSpray,tex,dx,dy):
          lod>=1.?textureGrad(leafMass,tex,dx,dy):
          mix(textureGrad(leafSpray,tex,dx,dy),textureGrad(leafMass,tex,dx,dy),lod);
   // A stable group seed lets the same clusters fall in the shadow pass.
   if(species==16&&wxLand.z>.002){
    float vitality=.47*fract(dot(pigment.rgb,vec3(32.03,66.76,11.12)))+.53*t.r;
    t.a*=1.-smoothstep(vitality+.022,vitality+.164,wxLand.z*1.23);
   }
   vec3 face=normalize(cross(dFdx(P),dFdy(P)));
   float view=abs(dot(face,normalize(P-cameraPosition)));
   if(t.a*smoothstep(.058,.291,view)<mix(.424,.392,lod))discard;
   sprayRim=1.-smoothstep(.466,.961,t.a);
   return t.r;
 }
#endif
`;
const depth=`
uniform vec4 wxLand;
`+varyings+`
out vec4 o;
void main(){
 #ifdef SPRIG
 sampleLeaves(length(P),int(pigment.a*255.+.5));
 #endif
 o=vec4(1.);
}`;
const leafLight=`
 uniform vec3 skyInk,sunInk,soilInk;
 uniform vec3 leaf[4],wood[4],ivy[4];
 uniform sampler2D bark;
 uniform sampler2D relief,canopy;
 uniform mat4 lightMatrix;
 out vec4 o;
 float vis(vec3 p){
   vec3 st=(lightMatrix*vec4(p,1.)).xyz*.5+.5;
   vec3 edge=abs(st-.5);
   float limit=max(max(edge.x,edge.y),edge.z);
   if(limit>=.499)return 1.;
   float hit=0.;
   vec2 o=vec2(.66,.75)*.000247;
   for(int j=0;j<5;j++){
    o=mat2(-.737369,.67549,-.67549,-.737369)*o;
    vec2 uv=st.xy+o*sqrt(float(j)+.65);
    float hard=step(st.z-.000561,textureLod(relief,uv,0.).x);
    float leafVis=step(st.z-.00094,textureLod(canopy,uv,0.).x);
    hit+=hard*(.181+.819*leafVis);
   }
   return mix(.2*hit,1.,smoothstep(.42,.498,limit));
 }
 vec3 ramp(vec3 pal[4],float k){
   vec3 c=mix(pal[0],pal[1],smoothstep(.02,.27,k));
   c=mix(c,pal[2],smoothstep(.25,.52,k));
   return mix(c,pal[3],smoothstep(.50,.82,k));
 }
 void main(){
   vec3 ray=P-cameraPosition;
   float dist=max(.004,length(ray));vec3 d=ray/dist;
   int kind=int(pigment.a*255.+.5);
   vec3 n=normalize(N),c;
   float tw=dawn+dusk,ao=detail.y;
   vec3 hue=pigment.rgb;
   #ifdef SPRIG
    float r=sampleLeaves(dist,kind);
    float occ=vis(P+sun*.066);
    float ndl=dot(n,sun);
    // Smooth normal of each growing tip shapes the crown. The same four
    // campus pigment stops then resolve the individual painted leaves.
    float form=.354*ao+.087+.137*n.y+.146*ndl;
    float k=.864*form+.714*(r-.562)+clamp((hue.g-.56)*.78,-.202,.206)-.035;
    k=mix(k*.62+.02,k,occ);
    bool shrub=kind==43;
    float evergreen=kind==16?0.:1.;
    vec3 tone=shrub?ramp(ivy,k):kind==21?ramp(wood,k):ramp(leaf,k);
    vec3 tint=clamp(hue/max(.04,hue.g)*vec3(1.39,1.,1.88),vec3(.71,.83,.71),vec3(1.27,1.17,1.35));
    float sunny=.36+.64*smoothstep(-.35,.55,ndl)*mix(.35,1.,occ);
    vec3 ambient=mix(soilInk*.8,skyInk,.55+.45*n.y);
    vec3 linear=tone*tint*(ambient*1.05*(.62+.38*ao)+sunInk*sunny);
    float through=pow(max(dot(d,sun),0.),4.);
    // Light passing through a spray turns the thinner painted edges warm.
    // Use the very same mask as the colour and shadow cutouts. Do not grow
    // the silhouette, even when a winter cluster is falling away.
    float edgeInk=smoothstep(.26,.76,r)*(.41+.59*ao);
    float scatter=through*occ*max(.28,n.y)*(1.-.71*wxAir.x);
    vec3 lightLeak=vec3(1.079,1.024,.866)*(.55+.31*edgeInk);
    linear+=tone*sunInk*scatter*lightLeak;
    float edgeGlow=through*edgeInk*(.17+.83*occ)*(1.-.79*wxAir.x);
    linear+=sunInk*vec3(.041,.032,.009)*edgeGlow*(1.-night);
    linear*=mix(vec3(1.),mix(vec3(.60,.37,.29),vec3(1.66,1.05,.310),smoothstep(.16,.66,k)),dusk);
    linear*=mix(1.,.934,night);
    float groveTone=noise(P.xz*.197+vec2(.04,.141)*P.y);
    linear*=mix(vec3(.826,.929,.98),vec3(1.076,1.11,.883),groveTone);
    // Campus swatches and lights are linear, the park composite is display RGB.
    c=pow(max(linear,vec3(.0001)),vec3(.487));
    // Suppress saturated yellow fringes at grazing incidence.
    c+=vec3(.077,.035,.009)*through*occ*tw*smoothstep(.45,.87,r);
    c=mix(c,vec3(dot(c,vec3(.30,.55,.15))),.135);
    c/=1.+max(0.,max(c.r,c.g)-.864)*.76;
    vec3 base=c;
    c=wxLeaf(c,P,n.y,night,0.,evergreen);
    c=mix(c,base,.165*wxSeason.y+.117*wxSeason.z);
    c*=1.-.065*wxSeason.y;
    // Carry the sky colour through the thinner top sprays. Cover, paint
    // opacity and growth determine the rim without a screen-space outline.
    float high=smoothstep(-.73,.878,n.y+.28*ndl);
    float air=.52*ao+.27*high+.21*smoothstep(.13,.83,r);
    float bright=(1.-night)*(1.-.711*wxAir.x);
    float facing=.29+.71*smoothstep(-.25,.72,ndl);
    float back=.24+.76*smoothstep(-.23,.936,dot(sun,d));
    float rayLight=(.28+.72*occ)*(.38+.62*back)*(.37+.63*facing);
    float silk=rayLight*(.153+.382*air+.344*sprayRim);
    vec3 reflection=mix(vec3(.86,.944,.556),vec3(1.,.793,.341),dusk);
    reflection=mix(reflection,vec3(1.,.83,.683),dawn);
    vec3 fill=mix(vec3(.071,.12,.109),vec3(.142,.124,.114),tw);
    c+=fill*(.927-.58*air)*(1.-night)*(.87+.13*occ);
    c+=max(vec3(0.),reflection-c)*bright*silk*(.431+.709*dusk+.344*dawn);
    c+=night*vec3(.053,.078,.124)*(.62+.48*air);
    if(wxLand.x>.005){
      vec3 underside=pow(max(linear,vec3(.0001)),vec3(.50))*vec3(.58,.693,.806);
      // Snow gathers on upward sprays and leaves room for the cool
      // underside. Pigment and growth are stable when the canopy moves.
      float lee=clamp(.5-.5*dot(n.xz,vec2(.886,.463)),0.,1.);
      float fleck=.36*r+.24*groveTone+.25*ao+.15*lee;
      float cap=smoothstep(.169,.709,n.y*.455+ndl*.10+.81*fleck-.23*max(0.,d.y));
      vec3 frost=mix(vec3(.847,.913,1.),vec3(1.03,.91,.786),dusk);
      frost=mix(frost,vec3(.19,.25,.368),night);
      c=mix(c,mix(underside,c,.11+.89*cap),smoothstep(.016,.32,wxLand.x));
      c=mix(c,frost,smoothstep(.46,.94,wxLand.x)*cap*occ*edgeInk*.228);
    }
   #elif defined(SWARD)
    float occ=vis(P+vec3(0.,.017,0.));
    float q=smoothstep(-.31,.72,dot(n,sun));
    float scatter=pow(max(dot(sun,d),0.),4.);
    vec3 sky=mix(soilInk,skyInk,.77);
    c=hue*sqrt(max(sky*.763+sunInk*(.178+.74*q*occ),vec3(.0)));
    c+=hue*vec3(.38,.213,.052)*occ*(.23+scatter)*tw*tex.y;
    if(kind==81){
     c+=vec3(.115,.126,.061)*(1.-smoothstep(.02,.079,abs(tex.x-.5)))*tex.y*(1.-night);
    }
    float tip=smoothstep(.0,.63,tex.y);
    c*=mix(.909,1.041,tip);
    c+=hue*vec3(.161,.118,.047)*scatter*tip*occ*(1.-night)*(1.-.65*wxAir.x);
    c=grassLight(wxGrass(c),occ,tip);
    vec3 receiver=normalize(n+vec3(0.,wxLand.x*(.33+.56*tip),0.));
    c=wxGround(c,P,receiver,night,dusk);
    c*=1.-dot(contactAt(P),vec2(.282,.093))*(1.-.28*tip);
   #else
    float occ=vis(P+sun*.023);
    float r=texture(bark,tex*vec2(1.13,.47)).r;
    float ndl=max(0.,dot(n,sun));
    c=hue*(.731+.57*r)*(.45+.55*ao);
    c*=sqrt(max(vec3(.00002),mix(soilInk,skyInk,.47+.5*n.y)+sunInk*(.103+occ*ndl)));
    // Pale bark high on the lit side, cool wet fissures in the lee.
    float groove=smoothstep(.25,.63,r);
    c*=1.-wxLand.y*(1.-groove)*.151;
    c=wxGround(c,P,n,night,dusk);
    c*=1.-.112*(1.-smoothstep(.18,.76,ao))*(1.-.55*wxLand.x);
    c+=mix(vec3(.091,.068,.078),vec3(.029,.04,.065),night)*(.67+.33*ao);
   #endif
   float density=1.-exp(-(.0052+.0049*dusk+.0028*dawn)*max(dist-4.,0.));
   vec3 mist=mix(vec3(.522,.681,.788),vec3(.952,.753,.565),tw);
   c=mix(c,mix(mist,vec3(.085,.119,.216),night),density);
   o=vec4(wxAerial(c,P,night,dusk,.77),trackedAlpha(1.,P));
 }
`;

// Move the entire plant, including a wind-bent tip, by the displacement at
// its root. A blade has five vertices, a broad leaf seven. The sector split
// in grove.py may place the two halves of one plant in different buffers.
export function fitHerbs(herbs,sample,record){
 const count=herbs.reduce((n,g)=>n+g.attributes.position.count,0);
 const root=new Uint32Array(count),length=new Uint8Array(count),foot=new Uint8Array(count);
 function find(i){
  while(root[i]!==i)i=root[i]=root[root[i]];
  return i;
 }
 function join(i,j){
  const a=find(i),b=find(j);
  if(a===b)return;
  if(foot[a]<foot[b])root[a]=b;
  else root[b]=a;
 }
 let base=0;
 for(const g of herbs){
  const {uv,position}=g.attributes,ix=g.index.array;
  for(let i=0;i<position.count;i++){root[base+i]=base+i;foot[base+i]=+(uv.array[2*i+1]===0);}
  for(let i=0;i<ix.length;i+=3){
   join(base+ix[i],base+ix[i+1]);join(base+ix[i],base+ix[i+2]);
  }
  base+=position.count;
 }
 for(let i=0;i<count;i++)length[find(i)]++;
 const split=new Map();
 base=0;
 for(const {attributes:{position,uv,ink}} of herbs){
  const p=position.array;
  for(let i=0;i<position.count;i++){
   const id=base+i;
   if(length[find(id)]===(ink.array[4*i+3]===81?7:5))continue;
   const key=[p[i*3],p[i*3+1],p[i*3+2],uv.array[i*2],uv.array[i*2+1]].join();
   if(split.has(key))join(id,split.get(key));else split.set(key,id);
  }
  base+=position.count;
 }
 // The old path simply stopped near the trees. Return any plants that now
 // fall in the extension to the nearest verge without changing their count.
 const offset=new Float32Array(count*3);
 base=0;
 for(const {attributes:{position,ink}} of herbs){
  const p=position.array;
  for(let i=0;i<position.count;i++){
   const id=base+i;
   if(root[id]!==id||!foot[id])continue;
   const x=p[i*3],z=p[i*3+2];
   let dx=0,dz=0;
   const verge=sample(x,z,true);
   if(verge!==null&&verge>-.014){
    const ux=x<0?.536:.962,uz=x<0?.844:-.273;
    for(let j=1;j<=20;j++){
     const d=(j%2?1:-1)*Math.ceil(j/2)*.114;
     if(sample(x+ux*d,z+uz*d,true)<-.052){dx=ux*d;dz=uz*d;break;}
    }
   }
   const y=sample(x+dx,z+dz);
   if(y==null)continue;
   offset[3*id]=dx;offset[3*id+2]=dz;
   offset[3*id+1]=y-p[i*3+1]-(ink.array[4*i+3]===81?.015:.007);
  }
  base+=position.count;
 }
 // The second corner of a blade can be a few centimetres above a steep
 // bank. Sink the whole blade just enough to seat both corners, even
 // if its other half was decoded from a neighbouring sector.
 base=0;
 for(const {attributes:{position}} of herbs){
  const p=position.array;
  for(let i=0;i<position.count;i++){
   const id=base+i;
   if(!foot[id]||root[id]===id)continue;
   const j=find(id)*3;
   const y=sample(p[i*3]+offset[j],p[i*3+2]+offset[j+2]);
   if(y!==null)offset[j+1]=Math.min(offset[j+1],y-p[i*3+1]-.002);
  }
  base+=position.count;
 }
 base=0;
 for(const g of herbs){
  const p=g.attributes.position.array;
  for(let i=0;i<p.length;i+=3){
   const j=find(base++)*3;
   record?.(offset[j],offset[j+1],offset[j+2]);
   p[i]+=offset[j];p[i+1]+=offset[j+1];p[i+2]+=offset[j+2];
  }
  g.computeBoundingSphere();g.boundingSphere.radius+=.39;
 }
}

// Baked displacements are assigned in sector/vertex order. A run may
// cross a sector break, just like the two halves of a hand-painted sprig.
export function seatHerbs(herbs,{counts,shift}){
 let at=0,next=0,x,y,z;
 for(const g of herbs){
  const p=g.attributes.position.array;
  for(let i=0;i<p.length;i+=3){
   if(!next){
    next=counts[at];x=shift[3*at];y=shift[3*at+1];z=shift[3*at+2];at++;
   }
   p[i]+=x;p[i+1]+=y;p[i+2]+=z;next--;
  }
  g.computeBoundingSphere();g.boundingSphere.radius+=.39;
 }
}

// Both the lookout and the streets use the original trees. Share the
// decode and the WebGL texture until the last active or parked visit ends.
let canopy;
export function canopyMaps(en,Bn){
 let lease;
 function load(){
   if(lease)return lease.ready;
   if(!canopy){
     const entry={users:0,tiles:{}};
     async function tile(key,name){
       const image=new Image();
       image.src=new URL('assets/'+name+'.webp',document.baseURI).href;
       await image.decode();
       if(!entry.users)return;
       const t=new en(image);t.flipY=false;
       if(key==="bark")t.wrapS=t.wrapT=Bn;
       t.anisotropy=4;t.needsUpdate=true;entry.tiles[key]=t;
     }
     entry.ready=Promise.all([tile("bark","bark.c695b8390e"),tile("leafMass","leafmass.11bc6dfbdd"),
       tile("leafSpray","leafspray.2015d28267")]).then(()=>entry.tiles);
     canopy=entry;
   }
   lease=canopy;lease.users++;return lease.ready;
 }
 function dispose(){
   if(lease&&!--lease.users){
     for(const t of Object.values(lease.tiles))t.dispose();
     canopy=null;
   }
   lease=null;
 }
 return {load,dispose};
}

export function makeGrove({scene,shared,common,Mesh,Geometry,Attribute,De,No,Ze,en,Bn,se,X,lightPresets,palettes}){
 const maps=canopyMaps(en,Bn),materials=[],herbs=[];
 let freed=false,wood;
 const uniforms={...shared,leafMass:se(null),leafSpray:se(null),bark:se(null),
    sunInk:se(new X()),skyInk:se(new X()),soilInk:se(new X())};
 for(const key of ['leaf','wood','ivy'])uniforms[key]=se(palettes[key]);
 function changeTime(time){
   const m=lightPresets[time];
   uniforms.sunInk.value.copy(m.sun);uniforms.skyInk.value.copy(m.sky);uniforms.soilInk.value.copy(m.ground);
 }
 // Allocate before the first await so the real programs can link while
 // network, image decode and the terrain workers are running.
 const layers={};
 for(const [layer,tag] of Object.entries({branches:'BRANCH',flora:'SPRIG',herb:'SWARD'})){
   const options={glslVersion:No,side:Ze,defines:{[tag]:1},vertexShader:vertex,uniforms};
   const mat=new De({...options,defines:{[tag]:1,UTATSU_WIND:1,TRACK_MOTION:1},
    fragmentShader:common+varyings+motion+leafLight});
   // Keep cutout shadows on foliage, not solid cards or rainproof roofs.
   if(layer!=='herb')mat.userData.depth=new De({...options,fragmentShader:depth});
   layers[layer]=mat;materials.push(mat);
 }
 function mesh(packet){
   wood=packet.wood;
   for(const {layer,position,normal,uv,ink,growth,ix,box} of packet.groups){
     if(!layers[layer])throw Error('Invalid Utatsu planting group');
     const g=new Geometry();
     if(box){
       g.computeBoundingSphere();
       g.boundingSphere.center.set((box[0]+box[3])*.5,(box[1]+box[4])*.5,(box[2]+box[5])*.5);
       g.boundingSphere.radius=box[6]+.39;
     }
     g.setAttribute('position',new Attribute(position,3));
     g.setAttribute('normal',new Attribute(normal,3,true));
     g.setAttribute('uv',new Attribute(uv,2));
     g.setAttribute('ink',new Attribute(ink,4,true));
     g.setAttribute('growth',new Attribute(growth,2,true));
     g.setIndex(new Attribute(ix,1));
     if(layer==="herb")herbs.push(g);
     const m=new Mesh(g,layers[layer]);
     m.name='Utatsu / '+layer;
     m.userData.noShadow=layer!=='branches';
     m.userData.plantShadow=layer==='flora';
     m.renderOrder=layer==='branches'?1:layer==='herb'?2:3;
     scene.add(m);
   }
 }
 async function load(read){
   const [tiles]=await Promise.all([maps.load(),read('grove.bin','grove').then(data=>{if(!freed)mesh(data);})]);
   if(!freed)for(const key of Object.keys(tiles))uniforms[key].value=tiles[key];
 }
 // Terrain and planting data can decode in either order. Remove the original
 // trees only after both loads finish, leaving the terrain asset unmodified.
 function replant(woods,ground,seats){
   if(freed)return;
   if(seats)seatHerbs(herbs,seats);else fitHerbs(herbs,ground);
   const g=woods.find(g=>g.attributes.position.count===wood.vertices&&g.index.count===wood.count);
   if(!g)throw Error('Miharashidai planting data does not match terrain.bin');
   const original=g.index.array;
   const count=wood.cuts.reduce((n,[a,b])=>n-(b-a),wood.count);
   const kept=new original.constructor(count);
   let offset=0,start=0;
   for(const [a,b] of wood.cuts){
     if(a<start||a>=b||a%3||b%3||b>original.length)throw Error('Invalid woodland range');
     kept.set(original.subarray(start,a),offset);offset+=a-start;
     start=b;
   }
   kept.set(original.subarray(start),offset);
   g.setIndex(new Attribute(kept,1));
 }
 function dispose(){
   freed=true;
   for(const m of materials){m.userData.depth?.dispose();m.dispose();}
   maps.dispose();
 }
 return {load,replant,herbs,materials,changeTime,dispose};
}
