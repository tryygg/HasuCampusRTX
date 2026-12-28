import {motion} from "./walk-motion.js";
import {contactKinds,metalTop} from "./street-surfaces.js";
// Shared ink, light and water for the Kanazawa walks. Colours are authored in
// the same display space as the campus sky and its native DLAA presentation pass.
import {common} from "./park.js";
export const vertex=`
in vec4 ink;
in vec2 detail;
out vec3 wp,nrm;
out vec2 stMap;
out vec4 al;
out vec2 f;
uniform vec4 wxWind,wxLand,wxSeason,wxAir;
uniform int inkLayer;
uniform float walkLife;
#ifdef WALK_PENDANT
in vec4 suspension;
vec3 walkDeform(vec3 p,float time,vec3 wind,int k){
 // Each painted face, lettering quad and frame uses one pivot and phase.
 // Sheltered signs flex at their lower clip. Street lanterns swing from
 // a fixed bracket, with a slower period and the roof damping the wind.
 bool tag=suspension.w<0.;
 float seed=abs(suspension.w)*12.81;
 float t=time*(tag?3.84:2.12)+.13*sin(.72*time+seed);
 float sway=sin(t+seed)+.38*sin(1.62*t-seed);
 float strength=min(1.5,wind.z)*.72+.22;
 vec2 tilt=(tag?.029:.017)*strength*(sway*vec2(.89,.42)+
     vec2(.22*sin(.74*t),.41*sin(t*.56+seed))+wind.xy*.26);
 vec3 q=p-suspension.xyz;
 // Orthogonal small-angle rotations around local X and Z. The closed
 // form avoids four more transcendental calls for every label vertex.
 vec2 c=1.-.5*tilt*tilt;
 q.xy=mat2(c.x,tilt.x,-tilt.x,c.x)*q.xy;
 q.zy=mat2(c.y,tilt.y,-tilt.y,c.y)*q.zy;
 return suspension.xyz+q;
}
#endif
#ifdef NOREN
// Attributes exist only on existing cloth meshes. Two imprints accommodate
// vertical subtitles and the pale/dark brush lettering in Higashi.
in vec3 hems,mark0,mark1,glyph0,glyph1;
out vec4 panel0,panel1;
flat out vec3 ink0,ink1;
void transferInk(vec3 mark,vec3 glyph,out vec4 patchUV,out vec3 pigment){
 vec2 extent=vec2(mod(glyph.z,4096.),floor(glyph.z/4096.));
 patchUV=vec4(glyph.xy+mark.xy*extent/4096.,mark.xy);
 pigment=mod(floor(mark.z/vec3(65536.,256.,1.)),256.)/255.;
}
#endif

#ifdef TRACK_MOTION
uniform vec4 motionFrame;
uniform vec4 motionWind;
out vec4 priorPart;
#endif
#if !defined(FLORA) && !defined(NOREN) && !defined(WALK_PENDANT) && !defined(WATER_SURFACE)
#define EXHIBIT_PARTS
void animatePart(inout vec3 p,inout vec3 axis,float time,int k){
 #ifdef RIDE
 // The carousel uses the painted material indices. Other rides use 104–111.
 if(k<95){
   float a=.225*time;
   mat2 spin=mat2(cos(a),-sin(a),sin(a),cos(a));
   vec2 hub=vec2(1.,-55.);
   p.xz=hub+spin*(p.xz-hub);
   axis.xz=spin*axis.xz;
   float stroke=floor(detail.x*255.+.5);
   if(stroke>0.)p.y+=.169*sin(time*1.61+(stroke-1.)*.392699082);
 }
 #endif
 if(k<95)return;
 // Notojima. UV carries each animal's signed turning radius and starting phase.
 // In the stored mesh the nose is +X. Bend before the rigid path transform.
 if(k>=95&&k<=98){
   vec2 pool=k==98?vec2(-8.,-43.):k==97?vec2(1.,13.):vec2(30.,39.);
   float dir=sign(uv.x), radius=abs(uv.x), seed=mod(uv.y,8.);
   bool cetacean=uv.y>7.&&uv.y<15.;
   bool redTank=k==97&&uv.y>23.;
   bool skate=uv.y>15.&&!redTank;
   if(redTank)pool=vec2(-8.748,12.71);
   vec2 orbit=radius*vec2(1.,k==98?1.125:1.);
   if(redTank)orbit=radius*vec2(.571,4.723);
   vec2 rest=pool+orbit*vec2(sin(seed),cos(seed));
   vec2 body=p.xz-rest;
   float pace=k==96?.145:k==97?.318:skate?.162:cetacean?.237:k==98?.198:.219;
   float angle=seed+dir*time*pace;
   float tail=detail.x;
   float beat=time*(k==96?2.15:cetacean?3.46:skate?2.71:8.66)+seed*2.0-tail*5.3;
   float flex=tail*tail*sin(beat);
   if(cetacean){
     p.y+=.21*flex;
     body.y+=.045*flex;
   }else if(skate){
     p.y+=.195*abs(body.y)*sin(beat+tail*3.2-2.*abs(body.y));
   }else{
     body.y+=flex*(k==96?.415:k==97?.044:.058);
   }
   float s=sin(angle),c=cos(angle);
   // Match spinal curvature to the turn, keeping the tips of long tails inside the tank.
   body.y-=dir*body.x*body.x*(k==96?.064:.027);
   vec2 forward=normalize(vec2(c*orbit.x,-s*orbit.y))*dir;
   mat2 heading=mat2(forward,vec2(-forward.y,forward.x));
   p.xz=pool+orbit*vec2(s,c)+heading*body;
   p.y+=sin(angle*2.+seed+time*.273)*(k==96?.207:cetacean?.14:.051);
   if(k==97&&!redTank&&!skate){
     // The gallery school descends beside the acrylic, then rises over the arch.
     float descend=smoothstep(1.83,3.14,abs((pool+orbit*vec2(s,c)).y-13.));
     p.y-=descend*(.78+.227*sin(seed*4.+angle));
   }
   axis.xz=heading*axis.xz;
 }
 if(k==101){
   float beat=time*1.721+detail.x*6.283185;
   if(uv.y>1.){
     // Aeration columns: UV.y is the height of the entire column.
     float lift=fract(detail.x+time*(.127+.016*cos(detail.x*62.)));
     p.y+=(lift-detail.x)*uv.y;
     p.xz+=vec2(sin(beat+p.y),cos(beat+p.y*1.3))*.043;
   }else{
     // Medusae pulse and their oral arms trail the bell by a varying delay.
     p.x+=sin(beat-p.y*2.74)*.021;
     p.y+=.056*cos(beat*.82)+.016*sin(beat-p.y);
     p.z+=.023*cos(beat+p.y*2.);
   }
 }
 if(k>=104 && k<=111){
    float a=0.;
    if(k<=106 || k==108 || k==109){
       bool wheel=k<=106;
       vec3 center=wheel?vec3(46.,26.8,-89.):vec3(-16.,14.6,-81.);
       vec3 dir=wheel?vec3(.825335615,0.,.564642473):vec3(.900447102,0.,.434965534);
       a=wheel?time*.0104719755:(k==108?1.:-1.)*.87*sin(time*.81);
       mat2 spin=mat2(cos(a),sin(a),-sin(a),cos(a));
       vec2 local=vec2(dot(p-center,dir),p.y-center.y);
       if(k==105){
          float phaseG=floor(detail.x*255.+.5)*.31415926536;
          local=24.2*vec2(cos(phaseG),sin(phaseG));
       }else{
          vec2 localN=vec2(dot(axis,dir),axis.y);
          vec2 dn=spin*localN-localN;
          axis+=dn.x*dir+vec3(0.,dn.y,0.);
       }
       vec2 dp=spin*local-local;
       p+=dp.x*dir+vec3(0.,dp.y,0.);
    }else if(k==107){
       // Rising slowly and bouncing to rest. The brake stroke remains above the deck.
       float t=mod(time,22.);
       float lift=smoothstep(2.,9.,t)*(1.-smoothstep(9.2,10.64,t));
       lift+=.54*smoothstep(10.64,11.91,t)*(1.-smoothstep(11.91,13.15,t));
       lift+=.29*smoothstep(13.15,14.11,t)*(1.-smoothstep(14.11,15.06,t));
       lift+=.11*smoothstep(15.06,15.7,t)*(1.-smoothstep(15.7,16.32,t));
       p.y+=lift*7.86;
    }else{
       vec2 pivot=k==110?vec2(-38.,-14.):vec2(-50.,-49.);
       a=time*(k==110?.34:-.247);
       mat2 yaw=mat2(cos(a),-sin(a),sin(a),cos(a));
       p.xz=pivot+yaw*(p.xz-pivot);
       axis.xz=yaw*axis.xz;
    }
 }
// Only carved wheels, the bob, light and fishing floats carry these tags.
 if(k>=112&&k<=114){
    vec2 axle=k==112?vec2(-.288,1.775):k==113?vec2(.428,1.775):vec2(0.,1.543);
    float turn=k==112?-.41*time:k==113?.615*time:.394*sin(3.46*time);
    mat2 spin=mat2(cos(turn),sin(turn),-sin(turn),cos(turn));
    p.xy=axle+spin*(p.xy-axle);
    axis.xy=spin*normal.xy;
 }else if(k==115){
    float turn=.5235987756*time;
    mat2 spin=mat2(cos(turn),sin(turn),-sin(turn),cos(turn));
    p.xz=vec2(-111.5,109.5)+spin*(p.xz-vec2(-111.5,109.5));
    axis.xz=spin*normal.xz;
 }else if(k==116){
    float phase=dot(p.xz,vec2(.756,.474));
    p.y+=.044*sin(phase+1.74*time)+.021*sin(phase*1.627-2.21*time);
 }
 // Turbines on the crest opposite the bay. The rotor has its own fixed hub.
 if(k==118&&detail.x>.96){
   float a=time*.857+.011*uv.x;
   mat2 spin=mat2(cos(a),sin(a),-sin(a),cos(a));
   p.xy=uv+spin*(position.xy-uv);axis.xy=spin*normal.xy;
 }
}
#endif
// The previous pose must use the last captured wind as well as its clock.
// Keep all offsets in metres, before reflection and jittered projection.
vec3 windPosition(vec3 p,float time,vec3 flow,int k){
 float phase=dot(p.xz,vec2(.291,.246));
 #ifdef FLORA
   float breeze=detail.x*mix(.85,1.38,smoothstep(2.,8.,p.y));
   float wave=sin(time*1.2-phase)*.083+sin(2.08*time+phase*2.13+p.y)*.052;
   p.xz+=flow.xy*breeze*(.073+wave);
   p.y+=.018*flow.z*breeze*sin(time*2.07+phase*2.+p.y);
 #else
 if(inkLayer==1){
   p.xz+=flow.xy*detail.x*(.033+.039*sin(time*1.2-phase))*((k==74||k==32)?3.48:1.0);
 }else if(inkLayer==4&&k==13&&p.y<2.1&&walkLife>.5){
   // The poles and top bindings stay fixed. The taut lines follow the
   // motion of the branch tips, including the little knots at their feet.
   float sway=.011*sin(1.59*time-phase)+.004*cos(2.27*time+.79*phase);
   p.xz+=(flow.xy/(1.+.38*length(flow.xy)))*sway*(1.-.42*wxLand.x);
 }else if(inkLayer==3){
   #ifdef NOREN
   // Compute pressure on the panel, not a translation of the whole curtain.
   // The upper sleeve stays on the pole. The sewn hems share the same field.
   float t=clamp(hems.z,0.,1.),exposure=detail.x/max(.01,t);
   float speed=max(flow.z,0.)/(1.+.27*max(flow.z,0.));
   vec2 wind=flow.xy/(1.+.27*max(flow.z,0.));
   float pulse=sin(time*1.63-3.87*phase-.82*t);
   float curl=sin(time*2.57+dot(p.xz,vec2(3.13,-2.96))-.74*t);
   float bend=.78*dot(wind,hems.xy)+speed*(.39*pulse+.19*curl);
   float lengthScale=mix(.045,.094,smoothstep(.038,.626,exposure));
   float drift=lengthScale*t*(.21+.79*t)*clamp(bend,-.306,.897);
   // The same cross breeze reaches both edges of adjacent panels. Keep
   // lateral motion below 24 mm, including head-on views of the shop.
   vec2 along=wind-hems.xy*dot(wind,hems.xy);
   float pull=.61+.68*sin(1.85*time-1.83*phase-.34*t);
   vec2 sweep=along*t*t*pull*(.011+.259*lengthScale);
   sweep/=max(1.,length(sweep)*42.);
   p.xz+=hems.xy*drift+sweep;
   p.y+=.89*(drift*drift+dot(sweep,sweep));
   #endif
 }
 #endif
 if(k==65){
   p.z+=uv.y*(.041*cos(time*1.465+detail.x*42.+uv.y*4.)+.038*sin(time*1.8+p.x*3.2+uv.y*6.));
   p.x+=uv.y*.049*sin(time*1.22+detail.x*16.+uv.y*2.71);
 }
 if(k==55){p.y+=.081*detail.x*sin(p.x*11.+time*6.3+p.y*5.73);p.x+=.027*detail.x*cos(time*5.3+16.*p.y+p.z*12.);}
 if(k==87){
   // The top end of the cord is fixed. The paper strip and clapper drift together.
   float phase2=uv.x*19.71, t=detail.x;
   float swing=.187*sin(3.54*time+phase2)+.106*sin(1.27*time-phase2);
   float weight=smoothstep(.09,.9,t)*.064+t*.048;
   p.x+=weight*(.39*flow.x+1.24*swing);
   p.z+=weight*(.37*flow.y+.38*sin(2.39*time+phase2));
   p.y+=weight*.3*(swing*swing+.17);
 }
 #ifdef WALK_PENDANT
   if(walkLife>.5)p=walkDeform(p,time,flow,k);
 #endif
 return p;
}
void main(){
 float time=wxLand.w;int k=int(ink.a*255.+.5);
 #ifdef NOREN
   transferInk(mark0,glyph0,panel0,ink0);
   transferInk(mark1,glyph1,panel1,ink1);
 #endif
 vec3 p=windPosition(position,time,wxWind.xyz,k);
 al=ink;wp=p;nrm=normal;stMap=uv;f=detail;
 #ifdef EXHIBIT_PARTS
 animatePart(p,nrm,time,k);
 if(k>=104&&k<=111)al.a=(k==106?45.:k==105?22.:7.)/255.;
 wp=p;
 #endif
 #ifdef TRACK_MOTION
   // Inactive vertices retain a real position. A mixed triangle, e.g. a
   // fixed sleeve and moving hem, still interpolates in the proper space.
   priorPart=vec4(p,0.);
   #ifdef RIDE
     bool moving=true;
   #elif defined(WALK_PENDANT)
     bool moving=walkLife>.5;
   #elif defined(FLORA) || defined(NOREN)
     bool moving=true;
   #else
     bool moving=inkLayer==1||(inkLayer==4&&k==13&&p.y<2.1&&walkLife>.5)||k==55||k==65||k==87||(k>=95&&k<=98)||(k>=112&&k<=116)||(k==118&&detail.x>.96);
   #endif
   #if defined(FLORA) || defined(NOREN)
     vec3 offset=p-cameraPosition;
     moving=dot(offset,offset)<2500.;
   #else
     if(inkLayer==1){
       vec3 offset=p-cameraPosition;
       moving=detail.x>.001&&dot(offset,offset)<2500.;
     }
   #endif
   if(moving&&motionFrame.w>.5){
     vec3 old=windPosition(position,motionFrame.z,motionWind.xyz,k);
     #ifdef EXHIBIT_PARTS
       vec3 axis=normal;
       // RIDE also uses ordinary paint indices (k<95) for the carousel.
       // Use the same dispatch as the current pose, including its stroke.
       animatePart(old,axis,motionFrame.z,k);
     #endif
     priorPart=vec4(old,1.);
   }
 #endif
 #ifdef WATER_SURFACE
 // Masuhogaura. Distances perpendicular to the measured coast are in metres.
 if(k==117){
   float s=uv.x,z=p.z;
   float pa=.724*s+.052*z+1.459*time+.45*sin(.247*z+.399*time)+.63*cos(.069*z-.13*time);
   float pb=.327*s-.097*z+.944*time+.46*sin(z*.163);
   float pc=1.981*s+.233*z+2.569*time;
   float a=.087+.041*smoothstep(.3,4.2,s);
   float wave=a*(sin(pa)+.208*sin(2.*pa-.64))+.046*sin(pb)+.014*sin(pc);
   float keep=(1.-smoothstep(12.,42.,s))*smoothstep(-3.,-.97,s);
   p.y+=wave*keep;
   wp=p;
   float dx=a*.724*(cos(pa)+.416*cos(2.*pa-.64))+.01505*cos(pb)+.0277*cos(pc);
   float dz=a*(.052+.11*cos(.247*z+.399*time)-.043*sin(.069*z-.13*time))*
      (cos(pa)+.416*cos(2.*pa-.64))+.046*(-.097+.075*cos(z*.163))*cos(pb)+.0033*cos(pc);
   nrm=normalize(vec3(.763*dx*keep,1.,-.763*dz*keep));
 }
 #endif
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
}`;
const shared=`
uniform int inkLayer;
in vec3 wp,nrm;
in vec2 stMap;
in vec4 al;
in vec2 f;
uniform sampler2D foliage,sprays,brushes;
uniform vec4 wxLand,wxSeason,wxAir;
float groupHash(vec2 p){
 vec3 q=fract(p.xyx*vec3(.1031,.103,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);
}
vec4 cutout(int k){
 // Compute derivatives before atlas selection. Derivatives of fract(uv) are
 // discontinuous at a tile boundary, even for a smooth surface.
 vec2 dx=dFdx(stMap),dy=dFdy(stMap);
 // Atlas sprays occupy rows [0,2). Masuho also carries explicit blade
 // and petal outlines. Reuse this test for their colour and shadow passes.
 if((k==20||k==51)&&stMap.y>2.){
  if(k==51&&(wxSeason.x+wxSeason.y<.49||wxLand.x>.19))discard;
  return vec4(.91,.91,.91,1.);
 }
 vec4 t=vec4(0.);
 if(k==17||k==19||k==20||k==50||k==51){
  vec2 tile=vec2(mod(floor(stMap.x),2.),float(k==17?0:k==19?1:k==20?2:3));
  vec2 scale=vec2(.5,.25);
  t=textureGrad(brushes,(tile+fract(stMap))*scale,dx*scale,dy*scale);
 }else if(k==21&&f.x<.04){
  t=textureGrad(foliage,stMap,dx,dy);
 }else{
  t=textureGrad(sprays,stMap,dx,dy);
 }
 float a=t.a;
 if((k==16||k==19||k==18)&&wxLand.z>.001){
  float energy=.48*groupHash(floor(wp.xz*2.+wp.y*.55))+.52*t.r;
  a*=1.-smoothstep(energy+.025,energy+.137,wxLand.z*1.15);
 }
 if(k==51)a*=wxSeason.x;
 if(a<.34)discard;
 return t;
}
`;
export const depthFragment=shared+`
out vec4 o;
void main(){
 if(inkLayer==1&&int(al.w*255.+.5)==74&&wxLand.z>(.26+.55*al.g+.31*al.r))discard;
#ifdef FLORA
 cutout(int(al.w*255.+.5));
#endif
 o=vec4(1.);
}`;
const lighting=`
uniform mat4 lightMatrix,waterVP;
uniform sampler2D relief,reflector,bark,lettering,jets;
uniform vec4 lampPos[20],lampInk[20];
uniform vec4 roomMin[8],roomMax[8];
uniform int roomCount;
uniform vec3 roomLight;
uniform float reflectPass,waterY,shadowSize,localMist,sceneMode;
uniform float walkLife;
// The market has two stacked shops. Evaluate their volume test once per
// shaded point so lamps, weather, fog and the native mask cannot disagree.
bool sheltered;
uniform vec3 waterTint;
out vec4 o;
#ifdef NOREN
in vec4 panel0,panel1;
flat in vec3 ink0,ink1;
vec4 dyed(vec4 cloth,vec4 mark,vec3 pigment){
 vec2 dx=dFdx(mark.xy),dy=dFdy(mark.xy);
 if(any(lessThanEqual(mark.zw,vec2(0.)))||any(greaterThanEqual(mark.zw,vec2(1.))))return cloth;
 float coverage=textureGrad(lettering,mark.xy,dx,dy).a;
 return mix(cloth,vec4(pigment,1.),smoothstep(.22,.64,coverage));
}
#endif
uniform highp sampler2D tableContact;
uniform vec4 tableAreas[2],tableCoords[2];
float supportShadow(vec3 p,int kind){
 for(int i=0;i<2;i++){
  vec4 region=tableAreas[i],coord=tableCoords[i];
  if(coord.x<=0.)break;
  if(any(lessThan(p.xz,region.xy))||any(greaterThan(p.xz,region.zw)))continue;
  vec4 sampleInk=textureLod(tableContact,p.xz*coord.xy+coord.zw,0.);
  if(kind==${metalTop}&&sampleInk.a<.5)return 0.;
  float level=dot(sampleInk.rg,vec2(256.,1.))*(255./2048.)-8.;
  return sampleInk.b*(1.-smoothstep(.0012,.0041,abs(level-p.y)));
 }
 return 0.;
}
// The original ten golden-angle offsets, in units of penumbra width.
const vec2 shadowDisk[10]=vec2[10](
 vec2(-0.76959217,0.09677710),vec2(0.81992823,-0.96544564),
 vec2(0.06062637,1.61351204),vec2(-1.33509815,-1.35179067),
 vec2(2.14500380,0.10729995),vec2(-1.82510221,1.51138496),
 vec2(0.35266197,-2.54826212),vec2(1.56808412,2.27197051),
 vec2(-2.86251712,-0.65533334),vec2(2.69777489,-1.53238523));
float vis(vec3 p,vec3 n,float range){
 vec3 st=(lightMatrix*vec4(p+n*(.008+.009*(1.-abs(dot(n,sun)))),1.)).xyz*.5+.5;
 float edge=max(abs(st.x-.5),abs(st.y-.5));
 if(edge>.4997||st.z>.999||st.z<.001)return 1.;
 float bias=(.011+.021*(1.-max(.0,dot(n,sun))))/shadowSize;
 // For large outdoor areas one shadow texel can cover several centimetres.
 // Reproject each horizontal receiver to the *sampled* texel centre. A large
 // constant bias would erase the contact shadows from seats and railings.
 float ratio=(shadowSize+.1)/(3.*shadowSize);
 float sy=max(.089,sun.y);
 float planeY=ratio*sqrt(max(0.,1.-sun.y*sun.y))/sy;
 float flatness=smoothstep(.972,.999,abs(n.y));
 vec2 dims=vec2(textureSize(relief,0));
 float v=0.;
 float width=mix(.000115,.000213,smoothstep(6.,60.,range));
 float slope=planeY*flatness;
 for(int j=0;j<10;j++){
  vec2 sampleUV=st.xy+shadowDisk[j]*width;
  float dy=(floor(sampleUV.y*dims.y)+.5)/dims.y-st.y;
  float cmp=st.z+dy*slope-bias;
  v+=step(cmp,textureLod(relief,sampleUV,0.).r);
 }
 return mix(v*.1,1.,smoothstep(.437,.5,edge));
}
// Closed volumes protect the interior from wet ground, snow and seasonal lighting.
bool interior(vec3 p){
 if(sceneMode>=5.){
  for(int i=0;i<8;i++){
   if(i>=roomCount)break;
   if(all(greaterThanEqual(p,roomMin[i].xyz))&&all(lessThanEqual(p,roomMax[i].xyz)))return true;
  }
  return false;
 }
 return sceneMode==4.&&p.y<2.74&&((abs(p.x+29.945)<2.49&&p.z>30.4&&p.z<40.84)||(abs(p.x-.83)<3.73&&p.z>58.74&&p.z<74.8));}
vec3 lanterns(vec3 p,vec3 n,vec3 ray,out vec3 reflected){
 reflected=vec3(0.);
 if(!sheltered&&sceneMode!=5.&&night+dusk<.001)return vec3(0.);
 vec3 sum=vec3(0.);
 for(int j=0;j<20;j++){
  // streets.js packs the selected lamps first and zeroes the unused tail.
  vec4 source=lampPos[j];
  if(source.w<=0.)break;
  vec3 v=source.xyz-p;
  float sq=dot(v,v),d=sq*source.w;
  // A wet paving stone sees the lantern along its reflected sightline.
  // Keep the soft stroke narrow across the lane and long towards the eye.
  // Piggyback on the selected lamps and never accumulate overlapping glare.
  if(ray.y>.0&&d<6.25&&v.y>.24){
   float along=dot(v,ray);
   vec2 off=vec2(v.x*ray.z-v.z*ray.x,v.y-along*ray.y);
   float shape=dot(off*off,vec2(3.69,.683));
   float streak=max(0.,1.-shape)*max(0.,1.-.16*d)*step(.1,along);
   reflected=max(reflected,lampInk[j].rgb*streak);
  }
  if(d>=1.)continue;
  float face=max(dot(n,v)*inversesqrt(max(.00001,sq)),0.);
  float falloff=(1.-d)*(1.-d)*(.27+.73*face)/(1.+d*5.);
  sum+=lampInk[j].rgb*falloff;
 }
 return sum*(sheltered?.763+.311*night:sceneMode==5.?(.616+.256*night):night+.31*dusk);
}
vec3 lanterns(vec3 p,vec3 n){
 vec3 unused;
 return lanterns(p,n,vec3(0.),unused);
}
vec3 fogAt(vec3 c,vec3 d,float range){
 float s=max(dot(sun,d),0.);
 vec3 h=mix(mix(vec3(.668,.811,.887),vec3(.914,.704,.576),dusk),vec3(.078,.114,.202),night);
 float w=1.-exp(-range*localMist*(.9+.23*dawn+.34*dusk));
 c=mix(c,h,w);
 c+=pow(s,11.)*(1.-exp(-range*.016))*vec3(.246,.167,.092)*(dusk+.48*dawn);
 if(sceneMode>=5.&&sheltered)return c;
 return wxAerial(c,wp,night,dusk,.69);
}
// World-scale wash ties the stone steps, paths and planted edges together.
// Keep the broad painted bands when the grain is smaller than a pixel.
float washField(vec2 uv){return noise(uv*.87);}
float wood(vec2 t,out float pore){
 vec2 dd=fwidth(t);
 float w=noise(t*vec2(1.17,5.9));
 t.y+=.017*w+.0035*sin(t.x*10.+t.y*5.);
 float mid=noise(t*vec2(2.7,69.))-.5;
 float tip=noise(t*vec2(7.,186.))-.5;
 float broad=sin(t.y*92.+14.*w+1.1*sin(t.x*2.));
 mid*=1.-smoothstep(.27,.96,dd.y*69.+dd.x*2.7);
 tip*=1.-smoothstep(.27,.96,dd.y*186.+dd.x*7.);
 pore=.5+.64*mid+.36*tip;
 return .997+.088*(w-.5)+.168*mid+.073*tip+.024*broad*(1.-smoothstep(.001,.037,dd.y));
}
float granite(vec3 p,out vec3 mineral){
 vec2 uv=p.xz+vec2(.61,.845)*p.y;
 vec2 dd=fwidth(uv);
 float px=max(dd.x,dd.y);
 float body=noise(uv*5.1),grain=noise(uv*18.);
 float cell=noise(uv*60.),crystal=noise(uv*171.+grain*2.5);
 cell=mix(cell,.5,smoothstep(.005,.019,px));
 crystal=mix(crystal,.5,smoothstep(.0018,.0078,px));
 mineral=vec3(grain,cell,crystal);
 return .76+.42*(.5*body+.28*grain+.22*cell)+.082*(crystal-.4)+.088*smoothstep(.73,.93,crystal);
}
float granite(vec3 p){
 vec3 mineral;
 return granite(p,mineral);
}
// Test both faces against the same overhead depth tile as the street.
// Rain must not leak into display cases or through a covered arcade.
vec3 paneRain(vec3 p,vec3 n,float range){
 if(walkLife<.5||wxAir.z<.015||range>=10.||abs(n.y)>.4||sheltered||walkCell.w<.5)return vec3(0.);
 // Use a consistent tangent for both sides. Only the highlight travels.
 vec2 tangent=vec2(n.z,-n.x)*sign(abs(n.x)>abs(n.z)?n.x:n.z);
 vec2 cell=vec2(dot(p.xz,tangent)*9.7,p.y*5.6);
 float seed=groupHash(floor(cell));
 float age=fract(wxLand.w*(.094+.116*seed)+seed*37.);
 vec2 q=fract(cell)-vec2(.19+.62*fract(seed*7.211),.73-age*age*.62);
 float width=.028+.006*range;
 // Only a droplet or its trail can contribute. Test their full support
 // before the two overhead lookups, including the soft fading edge.
 if(seed<=.24||abs(q.x)>=width||q.y<=-width||q.y>=.208)return vec3(0.);
 vec2 uv=(p.xz-walkCell.xy)*vec2(walkCell.z,-walkCell.z)+.5;
 vec2 off=n.xz*vec2(.26,-.26)*walkCell.z;
 float reach=max(openAbove(uv+off,p.y),openAbove(uv-off,p.y));
 if(reach<.01)return vec3(0.);
 float bead=1.-smoothstep(.013,width,length(q*vec2(1.,1.44)));
 float trail=(1.-smoothstep(.0,width*.61,abs(q.x)))*
             smoothstep(.0,.047,q.y)*(1.-smoothstep(.064,.208,q.y));
 float fade=smoothstep(0.,.124,age)*(1.-smoothstep(.76,1.,age));
 float wet=reach*wxAir.z*fade*(1.-smoothstep(3.,10.,range));
 return mix(vec3(.157,.191,.218),vec3(.208,.157,.11),night)*
        (bead+.31*trail)*wet*smoothstep(.24,.57,seed);
}
float windWaves(vec2 q,float time){
 vec2 a=vec2(.754,.657),b=vec2(-.592,.806);
 float t=time*.88;
 q+=vec2(noise(q*.61+t*.14),noise(q*.83-t*.102+21.5))*.771;
 return sin(dot(q,a)*3.27+t*.76)*.48+sin(dot(q,b)*4.55-t*.88)*.23+
  sin(dot(q,vec2(-.157,.988))*9.+t*1.61+sin(q.x*2.))* .114+
  (noise(q*vec2(3.3,8.5)+vec2(t*.712,-t))-.5)*.53;
}
`;
// The sky retains its analytic field. Surface grain uses the same smooth
// interpolation, with scalar samples from the periodic integer lattice.
const grain=common.slice(0,common.indexOf("float noise("))+`
uniform highp sampler2D inkNoise;
float noise(vec2 p){
 vec2 i=floor(p),t=fract(p);t=t*t*(3.-2.*t);
 return textureLod(inkNoise,(i+t+.5)/2048.,0.).r;
}
`+common.slice(common.indexOf("float fbm("));
export const surfaceFragment=grain+shared.replace('uniform vec4 wxLand,wxSeason,wxAir;','')+lighting+motion+`
// Shared by opaque shopfronts and the translucent glazing pass.
void shadePane(int k,vec3 r,vec3 env,float rim,
               inout vec3 c,inout vec3 emit,out float shiny,inout float alpha){
 float sheen=smoothstep(.22,.8,noise(wp.xz*.176+wp.y*.36));
 float band=1.-smoothstep(.031,.212,abs(r.y+.122*r.x-.31-.08*sheen));
 c=mix(c,env,.26+.31*rim+.15*sheen);
 shiny=.395;
 c*=.906+.088*sheen;
 c+=mix(vec3(.041,.051,.059),vec3(.03,.024,.022),night)*band;
 if(k==38){alpha=.163+.31*rim;emit+=env*.296;}
 if(k==8&&f.x>.03){
   float shining=(sceneMode==3.||sceneMode==4.)?mix(.58,1.235,smoothstep(.15,.51,f.x)):1.;
   vec3 warm=mix(vec3(1.,.654,.347),vec3(.994,.775,.49),sheen*.76);
   emit+=warm*f.x*shining*(night+.23*dusk)*(.987-.117*rim);
 }
}
void main(){
 if(reflectPass>.5&&wp.y<waterY+.007)discard;
 vec3 delta=wp-cameraPosition;float dist=max(.02,length(delta));vec3 d=delta/dist;
 #ifdef NOREN
 const int k=33;
 #else
 int k=int(al.w*255.+.5);
 #endif
 #ifdef WALK_GLAZING
 // Steam and the ice bed are unlit. Bypass the room, horizon and
 // reflection work before looking up a surface normal.
 if(k==121){
  // Breath-thin condensation, lying across the chilled bed. No lighting
  // lookups, shadow rays or water distortion for these little wisps.
  if(dist>=8.){o=vec4(vec3(.793,.911,1.)*(1.-.18*night),0.);return;}
  vec2 p=stMap;float t=wxLand.w*.28;
  float curl=noise(vec2(p.x*2.6+f.x*28.+t,p.y*1.71-t*.71));
  float v=p.y+.26*(curl-.5);
  float edge=smoothstep(.0,.21,p.x)*(1.-smoothstep(.79,1.,p.x));
  float body=smoothstep(.0,.27,v)*(1.-smoothstep(.26,.92,v));
  float amount=edge*body*smoothstep(.18,.84,curl)*(1.-smoothstep(3.,8.,dist));
  o=vec4(vec3(.793,.911,1.)*(1.-.18*night),.15*amount*walkLife);return;
 }else if(k==65){
  float t=wxLand.w;vec2 a=stMap;
  float n=noise(a*vec2(4.42,3.74)+vec2(t*.09+f.x*11.75,-t*1.251));
  float drift=walkLife*a.y*.082*sin(a.y*8.1-t*1.63+f.x*8.);
  float thin=1.-smoothstep(.035,.5,abs(a.x-.5+drift));
  float w=thin*(1.-smoothstep(.083,1.,a.y))*smoothstep(.0,.16,a.y);
  // A ceramic bowl has a much finer plume than the open oden pan.
  float plume=sceneMode==5.?.405+.061*walkLife:.193*(1.-smoothstep(2.,5.5,dist));
  vec3 steam=mix(vec3(1.,.958,.876),vec3(.918,.954,1.),.64*a.y);
  o=vec4(steam*(1.-.24*night),plume*w*smoothstep(.26,.712,n));return;
 }
 #endif
 vec3 n=normalize(nrm);
 if(dot(nrm,nrm)<.001)n=normalize(cross(dFdx(wp),dFdy(wp)));
 if(dot(n,d)>.0)n=-n;
 vec3 c=al.rgb,emit=vec3(0.);
 vec2 uv=wp.xz+vec2(.875,.663)*wp.y;
 float ao=.19+.81*f.y;
 float tw=dawn+dusk,shiny=.0;
 float alpha=1.;
 #ifdef NOREN
 float printed=0.;
 #endif
 #ifndef FLORA

 #if !defined(NOREN) && !defined(WATER_SURFACE) && !defined(WALK_PENDANT) && !defined(RIDE)
 // In-water lighting is local to the tanks, including after sunset.
 if(k>=95&&k<=103){
   float t=wxLand.w;
   vec2 q=wp.xz+wp.y*vec2(.355,.571);
   vec2 flow=q*1.37+vec2(sin(t*.387+q.y*1.45),cos(q.x*1.721-t*.295))*.419;
   float a=noise(flow+vec2(t*.142,t*.029));
   float b=noise(flow*1.282+vec2(.112*t,-t*.168)+a*.61);
   float grain=noise(flow*3.15-vec2(t*.278,.171*t));
   float edge=abs(.563*a+.382*b+.055*grain-.494);
   float caustic=(1.-smoothstep(.001,.048,edge))*(.453+.547*grain);
   float waves=caustic*.537+.54*b+.192*grain;
   float fade=1.-smoothstep(9.,25.,dist);
   float grazing=pow(max(.0,1.-abs(dot(n,d))),3.);
   float shine=pow(max(.0,dot(reflect(d,n),normalize(vec3(.103,.948,.263)))),39.);
   float facingSun=max(.0,dot(n,normalize(vec3(.437,.866,.239))));
   vec3 tint=vec3(.152,.698,.976);
   if(k<=98){
     float upper=.58+.42*n.y;
     float flood=.35+.34*upper+.29*facingSun+.307*waves;
     vec3 hue=k==98?vec3(.619,.877,1.):vec3(.543,.836,1.061);
     vec3 deep=k==98?vec3(.012,.41,.54):vec3(.024,.208,.507);
     if(k==97&&stMap.y>23.){
       hue=vec3(1.23,.846,.76);deep=vec3(.047,.373,.407);flood*=1.14;
     }
     float veil=1.-exp(-.024*dist);
     c=c*hue*flood+tint*(.034+.117*grazing+.133*shine);
     c=mix(c,deep,veil);
   }else if(k==99){
     // Rock and sand. The touch tank has a shallower layer of clear water.
     float crystal=noise(q*71.)*.43+noise(q*23.)*.57;
     float dim=.5+.5*ao;
     vec3 hue=f.x>.5?vec3(.988,.947,.792):vec3(.376,.828,1.);
     c=c*hue*dim*(.353+.191*facingSun+.396*waves+.269*crystal);
     c+=.051*waves*tint+(.121*shine+.025*grazing);
     if(f.x<.5){
       vec3 fogBlue=wp.z>24.?vec3(.015,.199,.503):vec3(.019,.337,.52);
       c=mix(c,fogBlue,.67*smoothstep(2.7,20.,dist));
     }
   }else if(k==100){
     // Surface, side and back walls. Light shafts converge towards the open surface.
     // Beer absorption hides the opposite side of the six-metre-deep pool.
     if(f.x>.51 && dot(nrm,d)<=.0)discard;
     float depth=clamp(wp.y*(wp.z>24.?.16:.201),0.,1.);
     float sheet=noise(vec2(dot(wp.xz,vec2(.814,.571))*.724+wp.y*.187+t*.058,wp.y*.071));
     float sunbeam=smoothstep(.497,.969,sheet)*(.331+.669*depth);
     c=c*(.441+.635*depth+.214*waves)+tint*(sunbeam*.266+caustic*depth*.152);
     if(abs(n.y)>.75){
       vec2 top=wp.z>24.?vec2(30.,39.):wp.z>0.?vec2(1.,13.):vec2(-8.,-43.);
       float light=pow(max(.0,1.-.105*length(wp.xz-top)),2.);
       c+=vec3(.446,.576,.477)*light*(.73+.44*waves);
     }else if(f.x>.51){
       float mist=.45+.49*depth;
       float causticShaft=noise(vec2(dot(wp.xz,vec2(.341,.647))+wp.y*.413-t*.054,wp.y*.073));
       c=mix(c,vec3(.026,.156,.568),.28);
       c+=vec3(.117,.288,.451)*mist*mist*smoothstep(.126,.941,causticShaft);
     }
   }else if(k==101){
     c=c*(.927+.364*grazing+.178*shine);
     alpha=stMap.y>1.?.31+.511*grazing:.29+.507*grazing;
   }else if(k==102){
     // Clear acrylic. Preserve the actual geometry behind it.
     float band=pow(max(.0,1.-abs(reflect(d,n).y-.612)),32.);
     c=c*(.487+.257*waves)+vec3(.38,.542,.63)*(grazing+.461*band);
     alpha=.041+.258*grazing+.072*band;
     if(f.x>.51){
       c+=.198*caustic+.32*shine;
       alpha=.108+.243*grazing+.167*caustic;
     }
   }else{
     // Subtle refracted sweep across the walkthrough and exhibition ceiling.
     float reach=f.x>.69?.69:f.x>.02?.23:.084;
     vec3 beam=vec3(.153,.722,.924);
     float fleck=pow(max(.0,sin(.57*t+.31*q.x+.24*q.y)),4.);
     c*=.697+.265*ao+.127*waves;
     c+=beam*reach*(.223*waves+.517*caustic+.226*fleck*waves)*fade;
     c+=vec3(.653,.378,.89)*.148*fleck*shine;
   }
   if(wp.x>20.&&wp.z< -20.)c*=1.-.51*night-.15*dusk;
   #ifdef TRACK_MOTION
     if(k<=98)alpha=trackedAlpha(alpha,wp);
   #endif
   o=vec4(c,alpha);
   return;
 }

 #endif
 // Tank surfaces use local lighting, including their own glass.
 sheltered=interior(wp);
 #ifdef WATER_SURFACE
 if(k==117){
   float t=wxLand.w,s=stMap.x,z=wp.z;
   vec2 p=wp.xz;
   float reach=1.-smoothstep(24.,126.,dist);
   float still=1.-smoothstep(156.,468.,dist);
   // Only the near shore carries coherent breakers. Cross-swells replace the
   // directional normal offshore. The smooth fade reaches zero at the horizon.
   if(still>.001){
    vec2 ripple=vec2(windWaves(p,t),windWaves(p*.941+vec2(.967,3.713),t*.932));
    float coastMix=1.-smoothstep(3.5,21.,s);
    vec2 wide=p*.093+vec2(.132*t,.058*t);
    vec2 roll=vec2(noise(wide+noise(wide*.629)),noise(wide.yx*.56+4.93))-.5;
    n.xz=mix(.046*roll,n.xz,coastMix)*still;
    vec2 storm=(.024+.017*wxWind.z+.027*wxAir.z)*ripple;
    n=normalize(n+vec3(storm.x,0.,storm.y)*(.39+.52*reach)*still);
   }else n=vec3(0.,1.,0.);
   float facing=clamp(dot(n,-d),0.,1.);
   vec3 shallows=mix(vec3(.458,.761,.737),vec3(.094,.579,.631),smoothstep(-.5,9.,s));
   vec3 deep=mix(vec3(.062,.407,.615),vec3(.033,.264,.465),smoothstep(16.,124.,s));
   vec3 dye=mix(shallows,deep,smoothstep(5.,47.,s));
   float shoal=noise(wp.xz*.103+vec2(.16*t,-.085*t));
   dye*=.951+.063*shoal+.033*noise(vec2(s*.61,z*.079)-t*.034);
   dye=mix(dye,dye*vec3(.969,.792,.733)+vec3(.184,.089,.082),dusk*.86);
   dye*=mix(vec3(1.),vec3(.16,.216,.344),night);
   vec4 proj=waterVP*vec4(wp,1.);
   vec2 u=proj.xy/max(proj.w,.001)*.5+.5;
   vec2 pert=n.xz*vec2(.083,.154)*(.41+.59*smoothstep(1.,25.,dist));
   vec3 sky=texture(reflector,clamp(u+pert,.004,.996)).rgb;

   float fres=.118+.528*pow(1.-facing,3.);
   // Blue water keeps its hue from the high promenade. Preserve the
   // warm grazing reflection in the sunset and the night sky.
   float noonBay=(1.-night)*(1.-dusk)*(1.-wxAir.x)*smoothstep(4.,13.,s);
   fres*=1.-.35*noonBay;
   dye=mix(dye,vec3(.024,.319,.695),.37*noonBay);
   c=mix(dye,sky*vec3(.866,.957,1.),fres);
   float hot=max(0.,dot(reflect(d,n),sun));
   vec3 shine=mix(vec3(.911,.938,.968),vec3(1.,.684,.357),dusk);
   float glint=pow(hot,52.)*.147+pow(hot,256.)*(.37+.08*reach);
   c+=shine*glint*(1.-night*.73)*(1.-.4*wxAir.z)*(.29+.71*still);
   if(s<19.&&still>.001){
    // The first phase matches the moving mesh. Use actual water depth
    // above the sloping strand to pin a narrow white lip and its broken wake.
    float a=.724*s+.052*z+1.459*t+.45*sin(.247*z+.399*t)+.63*cos(.069*z-.13*t);
    float height=wp.y-waterY+1.52*s/max(7.85,-59.4-(wp.x+s));
    float crest=sin(a)+.208*sin(a*2.-.64);
    // Scalar noise is bounded by one. Even a full fleck contributes at
    // most .115, so the crest threshold cannot fall below .418. Above
    // .314 metres the wash and its wake are also exactly zero.
    if(height<.314||crest>.4){
     float wash=noise(vec2(s*.85+t*1.12,z*1.91-.11*t));
     float lace=noise(vec2(s*3.41+2.91*t,z*4.12)+wash*.31);
     float foam=.59*wash+.31*lace+.1*shoal;
     if(walkLife>.5&&reach>.01){
      float fleck=noise(vec2(s*7.93+3.34*t,z*10.85+.18*t)+lace*.87);
      foam+=.23*reach*(fleck-.5);
     }
     float swash=1.-smoothstep(.011,.046+.164*foam,height);
     float whitecap=smoothstep(.906,1.16,crest+.57*(foam-.41)+.153*(shoal-.44))*
                    (1.-smoothstep(3.15,19.,s))*smoothstep(-.3,2.2,s);
     float froth=max(.89*swash,.916*whitecap)*(.28+.72*smoothstep(.23,.59,foam));
     float wake=1.-smoothstep(.024,.314,height);
     froth+=.326*wake*smoothstep(.46,.781,lace)+walkLife*.263*swash*(1.-swash);
     vec3 white=mix(vec3(.933,.987,1.),vec3(1.,.866,.727),dusk);
     white*=mix(vec3(1.),vec3(.268,.348,.509),night);
     c=mix(c,white,min(.915,froth)*still);
    }
   }
   o=vec4(fogAt(c,d,dist),163./255.);return;
 }
 #elif !defined(NOREN) && !defined(WALK_PENDANT) && !defined(WALK_GLAZING) && !defined(RIDE)
 if(k==118&&f.x<.4){
   float s=stMap.x;
   float t=wxLand.w;
   // Sand uses the opposite signed distance to the moving water grid.
   // A dark wet wash stays behind as the last thin film recedes.
   float shore=noise(wp.xz*.681);
   float strand=noise(wp.xz*2.21);
   float line=sin(.724*s-.052*wp.z-1.459*t-.45*sin(.247*wp.z+.399*t)-.63*cos(.069*wp.z-.13*t));
   float wet=1.-smoothstep(1.77,5.03,s+.27*line+.63*shore);
   float film=1.-smoothstep(.61,2.58,s+.36*line+.56*(shore-.5));
   float px=length(fwidth(wp.xz));
   float grain=px<.011?(noise(wp.xz*130.3)-.5)*(1.-smoothstep(.0026,.011,px)):0.;
   float grains=px<.03?(noise(wp.xz*44.)-.5)*(1.-smoothstep(.008,.03,px)):0.;
   float wavelet=sin(s*17.+1.71*shore+1.51*strand);
   float tint=.895+.067*strand+.057*shore+.061*grains+.091*grain;
   c*=vec3(.831,.819,.784)*(tint+.016*wavelet*(1.-smoothstep(4.,21.,dist)));
   c=mix(c,c*vec3(.711,.768,.837),wet*.887);
   c*=1.-.056*film;
   if(walkLife>.5&&s<3.3&&film>.001){
    // The spent lip of a wave extends a few centimetres above the moving
    // waterline. Colour the exposed sand, leaving the ocean mesh untouched.
    float rise=wp.y-waterY+.087*line-.046*sin(-.327*s-.097*wp.z+.944*t+.46*sin(.163*wp.z));
    float lace=1.-smoothstep(.006,.036+.068*strand,rise);
    float retreat=1.-smoothstep(.016,.131+.076*shore,rise);
    vec3 sky=mix(vec3(.537,.827,.914),vec3(1.,.747,.531),dusk);
    float gloss=(.086+.081*retreat)*(.71+.45*strand);
    vec3 wash=sky*gloss+vec3(.255,.281,.269)*lace*(.52+.48*strand);
    emit+=min(wash,vec3(.296,.321,.327))*film*(1.-.815*night)*(1.-wxLand.x);
   }
   shiny=.032+.151*wet+.104*film;
 }
 if(k==119){
   // Each pressed tile has a different clay tone, palm orientation, growth,
   // handedness and finger length. Anti-alias both the grout and impression.
   vec2 id=floor(stMap),q=fract(stMap)-.5;
   float seed=hash(id+floor(f.x*255.+.5)*.703);
   float seed2=hash(id.yx+f.x*82.51);
   float edge=max(abs(q.x),abs(q.y));
   float aa=clamp(max(fwidth(stMap.x),fwidth(stMap.y)),.002,.33);
   vec3 clay=id.y<2.?mix(vec3(.857,.653,.487),vec3(.996,.817,.579),seed):
     id.y<4.?mix(vec3(.449,.712,.737),vec3(.673,.881,.863),seed):
             mix(vec3(.851,.502,.532),vec3(1.,.781,.726),seed);
   clay=mix(clay,vec3(.789,.676,.544),.13+.22*seed2);
   float scale=.892+.184*seed2;
   float theta=(seed-.5)*.533;
   vec2 u=mat2(cos(theta),sin(theta),-sin(theta),cos(theta))*q/scale;
   u.x*=seed2>.523?1.:-1.;
   float sd=length((u+vec2(.007,.111))*vec2(.962,1.043))-.192;
   for(int i=0;i<5;i++){
     float j=float(i);
     vec2 start=vec2(-.138+j*.093,-.059);
     vec2 tip=vec2(-.195+j*.127,.335-.041*abs(j-1.61)-.058*max(0.,j-2.));
     tip.y+=.057*(hash(id+j*9.713+seed)-.54);
     if(i==4){start=vec2(.087,-.129);tip=vec2(.294,.054);}
     vec2 seg=tip-start;
     float t=clamp(dot(u-start,seg)/dot(seg,seg),0.,1.);
     float finger=length(u-start-t*seg)-((i==4?.063:.056)-t*.014);
     sd=min(sd,finger);
   }
   float imprint=1.-smoothstep(-.013-aa,.009+aa,sd);
   float rim=1.-smoothstep(.001,.036+aa,abs(sd));
   clay*=1.+(.064*rim-.198*imprint+.083*rim*sign(u.y+u.x*.35))*(1.-smoothstep(.047,.22,aa));
   clay*=.978+.039*noise(wp.xz*71.4+wp.y*31.);
   float grout=smoothstep(.458-.53*aa,.479+.53*aa,edge);
   c=mix(.925*clay,vec3(.551,.454,.388),mix(grout,.114,smoothstep(.046,.23,aa))*.699);
   shiny=.086;
 }
 #endif
 #endif
 if(inkLayer==1&&k==74&&wxLand.z>.001&&wxLand.z>(.26+.55*al.g+.31*al.r))discard;
 if(inkLayer==2){
   float coverage=texture(lettering,stMap).a;
   if(coverage<.39)discard;
   if(k==37)emit=c*night*.97;
 }
 #ifdef FLORA
   vec4 pigment=cutout(k);
   sheltered=interior(wp);
   n=normalize(nrm+vec3(.0,.23,.0));
   float sunlit=dot(n,sun);
   float light=vis(wp+vec3(0.,.032,0.),n,dist);
   float r=pigment.r;
   float w=.316*(r-.52)+.154*n.y+.167*sunlit+.332*(light-.65)+.187*(f.y-.76);
   if(k==17)w-=.022;
   if(k==21)c*=.722;
   if(k==20||k==21||k==43)w-=.121;
   float q=smoothstep(-.165,.58,w);
   vec3 dark=c*vec3(.51,.61,.726);
   vec3 lime=min(vec3(1.08),c*vec3(1.35,1.26,1.08)+vec3(.208,.177,.058));
   vec3 base=mix(dark,lime,q);
   base*=.879+.172*r+.117*smoothstep(.36,.77,r);
   if(k==18)base=mix(base,vec3(1.024,.727,.817)*(.596+.43*q+.082*r),wxSeason.x*.958);
   if(k==20){
    if(abs(waterY+14.55)<.01&&wp.x> -14.52&&wp.x<7.12){
     float tip=clamp((stMap.y>2.?3.-stMap.y:1.-fract(stMap.y)),0.,1.);
     // Match the sward under the blades. Dark roots, sunlit fine tips,
     // no hard black rectangle at the bottom of the shorter sprays.
     vec3 fresh=wxGrass(c*vec3(1.08,.941,1.03));
     base=fresh*(.825+.201*tip+.145*r)*(.67+.38*light);
     base+=vec3(.132,.099,.04)*tip*tip*light;
    }else base*=mix(.57,.88,1.-fract(stMap.y));
   }
   if(k==51)base=c*(.93+.24*q);
   base*=mix(vec3(.987,1.,.982),vec3(1.22,.869,.637),tw);
   base*=mix(vec3(1.),vec3(.168,.221,.354),night);
   base+=c*lanterns(wp,n)*1.19;
   float ever=(k==17||k==43||k==21||k==20||k==51)?1.:.0;
   // A single warm wash through the leaf tips facing away from the sun.
   // Keep the silhouette of the clump, even on the snowy evergreen sprays.
   float through=smoothstep(.32,.94,dot(d,sun))*(1.-smoothstep(-.71,.26,sunlit));
   through*=light*smoothstep(.29,.89,r)*(1.-night)*(1.-.78*ever);
   through*=(1.-.79*wxLand.x)*(1.-.71*wxAir.x);
   base+=through*(vec3(.094,.064,.012)+c*vec3(.127,.11,.031));
   vec3 uncovered=base;
   if(k==19&&wxSeason.z>.0){
    float hot=.5+.48*noise(wp.xz*.71+wp.y*.76);
    base=mix(base,mix(vec3(.628,.088,.046),vec3(1.,.555,.065),hot)*(.48+.713*q)*(1.-night*.69),wxSeason.z*.93);
   }else if(k!=51&&wxSeason.y+wxSeason.z+wxSeason.w+wxLand.x>.001)base=wxLeaf(base,wp,n.y,night,float(k==18),ever);
   if(ever>.5&&wxLand.x>.008&&k!=51){
    // Keep the dark undersides of needle sprays and low clipped shrubs.
    // The visible tips collect the densest cap on the top, between bundles.
    vec3 shaded=uncovered*mix(vec3(1.),vec3(.53,.684,.789),wxSeason.w);
    float m=noise(wp.xz*1.012+vec2(.677,-1.003)*wp.y);
    float exposed=.43*n.y+.16*sunlit+.195*r+.283*m+.141*q+.107*light;
    exposed-=.382*smoothstep(.04,.485,d.y);
    float cap=smoothstep(.414,.849,exposed+.046*(wxLand.x-.5));
    cap=mix(.093,.978,cap)*smoothstep(-.48,.21,n.y+.29*r);
    if(k==20)cap*=.58+.371*smoothstep(.04,.35,wp.y);
    base=mix(base,mix(shaded,base*(.881+.174*q),cap),smoothstep(.021,.221,wxLand.x));
   }
   base*=1.-wxLand.x*.058;
    #ifdef TRACK_MOTION
      alpha=trackedAlpha(alpha,wp);
    #endif
    o=vec4(fogAt(base,d,dist),alpha);return;
 #elif defined(WATER_SURFACE)
   float t=wxLand.w;vec2 p=wp.xz;
   if(k==82){
     // Ice with a blurred planar reflection, painted lines under the surface and
     // irregular arcs of skate marks. No weather ripples or outdoor sun glint.
     vec4 np=waterVP*vec4(wp,1.);
     vec2 tex=np.xy/np.w*.5+.5;
     float grain=noise(p*1.38+.4*noise(p*2.7));
     tex+=vec2(grain-.5,noise(p*1.84)-.5)*.0025;
     vec3 reflection=texture(reflector,tex).rgb*.28;
     for(int j=0;j<8;j++){
       float a=float(j)*2.4, r=.002+.00089*float(j);
       reflection+=texture(reflector,clamp(tex+vec2(sin(a),1.67*cos(a))*r,.002,.998)).rgb*.09;
     }
     vec3 ice=vec3(.842,.897,.928)*(.94+.07*grain+.02*noise(p*8.));
     vec2 q=abs(p);
     float edge=max(.009,min(.12,fwidth(p.x)*.54));
     float red=min(q.x-.091,abs(q.x-21.25)-.035);
     red=min(red,min(abs(length(p)-3.91)-.033,abs(length(q-vec2(15.1,5.1))-3.17)-.032));
     red=min(red,length(q-vec2(15.1,5.1))-.134);
     ice=mix(ice,vec3(.844,.382,.391),.67*(1.-smoothstep(-edge,edge,red)));
     ice=mix(ice,vec3(.229,.533,.817),.63*(1.-smoothstep(.091-edge,.091+edge,abs(q.x-7.43))));
     ice=mix(ice,vec3(.373,.595,.792),.7*(1.-smoothstep(.261-edge,.261+edge,length(p))));
     float skate=0.;
     for(int j=0;j<4;j++){
       vec2 g=p+vec2(float(j)*2.398,1.128*float(j));
       float a=1.279*float(j);
       g=mat2(cos(a),-sin(a),sin(a),cos(a))*g;
       g.y+=.18*sin(g.x*.91+floor(g.y*2.1))+.11*noise(g*.714);
       float v=g.y*(4.39+.72*float(j)),dw=max(.023,fwidth(v));
       skate+=max(0.,.032/dw)*smoothstep(.29,.76,noise(vec2(g.x*.63,v*.98)))*(1.-smoothstep(0.,dw,abs(fract(v)-.5)));
     }
     float edgeAO=smoothstep(.0,.53,min(11.-q.y,25.-q.x));
     c=mix(ice,reflection,.16+.305*pow(1.-abs(d.y),3.));
     c=c*(.89+.11*edgeAO)+.081*skate+.048*lanterns(wp,vec3(0.,1.,0.));
     o=vec4(c,201./255.);return;
   }
   float river=float(k==48||k==30);
   p+=vec2(.24,.715)*t*river;
   float w=windWaves(p,t),w2=windWaves(p+vec2(1.191,.614),t*.881);
   float scale=(.565+.44*wxWind.z+wxAir.z*.77+river*.54)*mix(1.,.51,smoothstep(30.,124.,dist));
   vec2 ripple=vec2(w,w2)*scale;
   if(wxAir.z>.002&&dist<36.){
    for(int h=0;h<2;h++){
     vec2 q=p*(h==0?1.77:2.15)+float(h)*.543;
     vec2 id=floor(q);float seed=hash(id);
     vec2 a=fract(q)-.5-(vec2(hash(id+.83),hash(id+8.56))-.5)*.45;
     float age=fract(t*1.62+seed*53.);
     float r=length(a);
     ripple+=wxAir.z*sin((r-age*.315)*170.)*exp(-abs(r-age*.315)*55.)*(1.-age)*a/max(.002,r);
    }
   }
   n=normalize(vec3(.033*ripple.x,1.,.025*ripple.y));
   vec4 proj=waterVP*vec4(wp,1.);
   vec2 u=proj.xy/proj.w*.5+.5;
   vec2 offset=ripple*vec2(.0057,.0095)*(.43+.57*smoothstep(1.,18.,dist));
   vec3 mirror=texture(reflector,clamp(u+offset,.002,.998)).rgb;
   float eta=max(0.,1.-abs(dot(n,d)));
   eta*=eta;
   float shallow=smoothstep(.112,.94,-d.y);
   vec3 dye=mix(waterTint,waterTint+vec3(.157,.163,.108),shallow);
   dye+=vec3(.019,.037,.033)*noise(p*1.6+.173*w);
   dye=mix(dye,dye*vec3(.74,.94,1.21),wxSeason.w);
   dye*=mix(vec3(1.),vec3(.17,.226,.324),night);
   float fres=mix(.31+.53*eta,.49+.43*eta,night);
   c=mix(dye,mirror*vec3(.915,1.,1.018),min(fres,.924));
   float glitter=pow(max(0.,dot(reflect(d,n),sun)),120.);
   if(glitter>.0005)c+=vec3(1.,.839,.655)*glitter*.308*vis(wp,vec3(0.,1.,0.),dist)*(1.-night*.57);
   c+=lanterns(wp,vec3(0.,1.,0.))*.148;
   if(sceneMode==1.){
    float shade=(1.-smoothstep(2.06,2.686,abs(wp.x)))*(1.-smoothstep(.48,1.52,abs(wp.z-.15)));
    c=mix(c,c*vec3(.91,.88,.78)+.02*dye,shade);
   }
   c*=.964+.037*w;
   o=vec4(fogAt(c,d,dist),163./255.);return;
 #else
 float ndv=min(1.,abs(dot(-d,n)));
 vec3 r=reflect(d,n);
 // Only a ray in the narrow horizon band can see the painted skyline.
 vec3 env=vec3(.12,.192,.164);
 if(r.y>-.334){
  vec3 upper=mix(horizon(r)*.41,vec3(.226,.57,.84),max(0.,r.y));
  upper=mix(upper,vec3(.044,.086,.149),night);
  if(r.y>=.03)env=upper;
  else env=mix(env,upper,smoothstep(-.21,.03,r.y+.124*noise(r.xz*8.)));
 }
 float rim=pow(1.-ndv,3.);
 // The transparent draw group contains only glazing, suspended mist,
 // aquarium acrylic and spray. Hinged assemblies carry wood, rice paper,
 // lacquer and printed ink. Keep heavy stone/ceramic code out of both.
 #if !defined(WALK_GLAZING) && !defined(WALK_PENDANT)
 #define WALK_FULL_PALETTE
 #endif
 #ifdef WALK_GLAZING
 // Glass, transparent spray and the acrylic exhibits are submitted in a
 // separate pass. None uses the opaque stone, food or joinery coatings.
 if(k==38||k==8||k==49){
  shadePane(k,r,env,rim,c,emit,shiny,alpha);
 }else if(k==64){
  float stripe=smoothstep(.7,.99,sin(stMap.x*17.6+stMap.y*4.+noise(wp.yz*3.41)));
  alpha=.131+.183*rim+stripe*.087+.414*f.x;
  c=mix(c,env,.255);emit+=vec3(.348,.245,.198)*(.6+stripe);shiny=.43;
 }else c*=.961+.082*noise(uv*18.4);
 #else
 // Kind 76 is a blind in Higashi and dyed silk elsewhere. Reuse the
 // fabric branch without changing the material ID for the lighting pass.
 int finishKind=k==76&&sceneMode!=4.?62:k;
 switch(finishKind){
  // Keep the woven paper knots soft at the edges.
  case 13:{
   float edge=1.-ndv;
   c*=.977+.05*noise(uv*24.);
   c+=edge*edge*(vec3(.032,.024,.018)+.05*c);
   shiny=.018;
   break;
  }
  case 1: case 58: case 59:{
   float grain;
   c*=wood(stMap,grain);shiny=k==58?.158:.048;
   if(k==58||k==59){
    float wear=noise(uv*vec2(12.,7.47))*.49+noise(uv*39.)*.36+.15*grain;
    float damp=1.-smoothstep(.07,.71,wp.y+.126*noise(uv*3.86));
    vec3 age=k==59?vec3(.594,.533,.462):vec3(.65,.407,.313);
    c=mix(c,age,smoothstep(.41,.861,wear)*(k==59?.349:.18));
    c*=1.-.241*damp;
    c*=.941+.115*grain;
   }
   n=normalize(n+.033*(grain-.5)*vec3(.31,.551,.77));
   break;
  }
 #ifdef WALK_FULL_PALETTE
  case 93:{
   // The clay path is built in sections. Its half-float UVs restart at
   // every section, so use one world-space course there. Dressed stones
   // elsewhere retain their individual layout, including clipped edges.
   bool clay=abs(f.x-191./255.)<.001;
   vec2 metric=wp.xz;
   vec2 course=clay?metric*vec2(1./.121,1./.226):stMap;
   vec2 da=clamp(fwidth(course),vec2(.0003),vec2(2.));
   float distPx=length(fwidth(metric));
   float fade=1.-smoothstep(.083,.39,max(da.x,da.y));
   vec2 jitter=vec2(noise(metric*13.54),noise(metric*16.22+53.))-.5;
   vec2 q=course+.0029*jitter;
   if(clay)q.y+=.5*mod(floor(q.x),2.);
   else q.x+=.5*step(.5,f.x)*mod(floor(q.y),2.);
   vec2 gap=abs(fract(q+.5)-.5);
   vec2 width=clay?vec2(.019,.011):vec2(.00216,.00251)+vec2(.00075*jitter.x);
   vec2 line=1.-smoothstep(width-da*.64,width+da*.64,gap);
   float warm=0.;
   if(clay){
    float tone=hash(floor(q)+vec2(12.,31.));
    c*=vec3(1.,.978,.914)*mix(vec3(1.),mix(vec3(.891,.864,.865),vec3(1.077,1.048,1.014),tone),fade);
    line*=.326*fade*min(vec2(1.),2.*width/da);
   }else{
    warm=(noise(floor(q)+vec2(6.8,3.1))-.5)*fade;
    line*=.192*min(vec2(1.),2.8*width/da)*(1.-smoothstep(vec2(.013),vec2(.058),da));
   }
   float vein=washField(uv);
   float cloud=noise(metric*4.72+vein*.72);
   float fleck=noise(metric*18.56+cloud*.93);
   float grain=noise(metric*112.19);
   float close=1.-smoothstep(.003,.019,distPx);
   c*=.993+.077*(vein-.5)+.054*(cloud-.5)+.078*(fleck-.5)+.051*warm;
   c+=vec3(.009,.001,-.014)*(warm+vein-.5);
   c*=1.+close*(.155*(grain-.5)+.082*smoothstep(.76,.96,grain));
   c*=1.-max(line.x,line.y);
   n=normalize(n+vec3(jitter.x,0.,jitter.y)*(.011+.024*close));
   shiny=.057;
   break;
  }
  case 92:{
   float patina=.51*noise(uv*2.4)+.31*noise(uv*8.)+.18*noise(uv*48.);
   c=mix(c*vec3(.494,.53,.47),c*vec3(1.33,1.41,1.41),smoothstep(.193,.776,patina));
   c+=vec3(.047,.037,.004)*pow(1.-ao,2.);
   shiny=.209;
   break;
  }
  case 90:{
   // Namako masonry. Physical diamond size with antialiased white lime joints.
   vec2 q=vec2(stMap.x+stMap.y,stMap.x-stMap.y)*2.821;
   vec2 edge=abs(fract(q+.5)-.5);
   float d=min(edge.x,edge.y),aa=clamp(fwidth(d),.003,.21);
   float line=1.-smoothstep(.036-aa,.036+aa,d);
   float crystal=granite(wp);
   c=mix(c*crystal,vec3(.929,.906,.844)*(.832+.19*crystal),line);
   shiny=.142;
   break;
  }
  case 83:{
   float t=stMap.y;
   float thin=fwidth(t);
   float tag=smoothstep(.01,.013,t)*(1.-smoothstep(.044,.046,t));
   float printInk=smoothstep(.084,.095,t)*(1.-smoothstep(.18,.19,t))*
       smoothstep(.25,.81,noise(vec2(stMap.x*141.,floor(t*147.))));
   c=mix(c,mix(vec3(.25,.172,.123),vec3(.89,.827,.638),float(c.g<.49)),.79*printInk*(1.-smoothstep(.002,.018,thin)));
   c=mix(c,vec3(.915,.878,.789),.73*tag);
   c*=1.-.28*(1.-smoothstep(.004,.015,t));
   shiny=.068;

   break;
  }
  case 112: case 113: case 114:{
   c*=.935+.099*noise(uv*53.);
   c+=vec3(.184,.124,.055)*rim;
   shiny=.284;
   break;
  }
  case 115:{
   emit=c*(.232+dusk*.384+night*1.296);
   shiny=.41;
   break;
  }
  case 116:{
   c*=.952+.069*noise(uv*41.);
   shiny=.194;
   break;
  }
 #endif
  case 60:{
   c*=.924+.072*noise(uv*16.)+.064*noise(uv*135.);
   float watermarks=noise(vec2((wp.x+wp.z)*9.6,wp.y*1.43));
   c-=smoothstep(.52,.854,watermarks)*.056;
   break;
  }
 #ifdef WALK_FULL_PALETTE
  case 61:{
   float px=length(fwidth(uv));
   float grit=noise(uv*184.);
   float grain=mix(noise(uv*74.),.5,smoothstep(.005,.019,px));
   grit=mix(grit,.5,smoothstep(.002,.0075,px));
   float lichen=washField(uv)*.27+noise(uv*vec2(5.1,2.36))*.34+noise(uv*25.)*.39;
   c*=1.001+.153*(lichen-.5)+.186*(grain-.5)+.152*(grit-.5);
   c*=1.-.116*smoothstep(.74,.89,grit)+.081*smoothstep(.83,.97,grain);
   c+=vec3(-.034,.013,-.087)*smoothstep(.62,.849,lichen);
   shiny=.03;
   break;
  }
  case 12: case 32:{
   float lines=texture(bark,vec2(stMap.x*.74,stMap.y*.54)).r;
   c*=.64+.52*lines+.244*noise(uv*8.7);
   c=mix(c,c*vec3(.684,1.21,.66),smoothstep(.59,.85,noise(uv*1.44))*.55);
   break;
  }
  case 2: case 39: case 24: case 3: case 27: case 41: case 42:{
   vec3 mineral;
   float m=granite(wp,mineral);
   c*=m;
   if(k==2||k==39){
    float lichen=smoothstep(.44,.69,washField(uv)*.3+noise(uv*2.47)*.36+mineral.x*.34);
    float moss=clamp(f.x+.26*n.y+.145-.31*abs(n.y-.45),0.,1.);
    c=mix(c,vec3(.328,.404,.149)*(.66+.51*m),lichen*moss);
    if(sceneMode<1.5)c*=.63+.37*smoothstep(.01,.43,wp.y);
    c*=.968+.119*(mineral.z-.5)+.036*smoothstep(.8,.93,mineral.z);
    c+=vec3(.105,.116,.104)*smoothstep(.82,.93,mineral.x);
    float pores=smoothstep(.676,.826,mineral.y*.8+mineral.x*.2);
    c*=1.-.184*pores;
   }
   if(k==24||k==42)shiny=.104;
   break;
  }
  case 4: case 5:{
   float px=length(fwidth(uv));
   #ifdef WALK_FULL_PALETTE
   if(k==5&&abs(waterY+14.55)<.01&&wp.x> -14.5&&wp.x<7.14){
    // Fine directional brush strokes under the 3D fringe, in metres.
    // Fade the two small scales before they can shimmer on the horizon.
    vec2 g=wp.xz;
    float patchTone=noise(g*vec2(.669,.334))*.51+noise(g*1.179)*.32+noise(g*3.073)*.17;
    float tuft=noise(g*vec2(5.2,3.7)+patchTone*2.2);
    float strokes=.5,seed=.5;
    if(px<.092){
     vec2 pull=mat2(.764,.645,-.645,.764)*g;
     strokes=mix(noise(pull*vec2(19.1,38.5)+tuft*1.633),.5,smoothstep(.013,.057,px));
     seed=mix(noise(g*81.3+strokes*.72),.5,smoothstep(.006,.025,px));
    }
    vec3 turf=mix(vec3(.239,.374,.196),vec3(.483,.557,.244),smoothstep(.129,.865,patchTone));
    turf+=vec3(.045,.042,.016)*smoothstep(.66,.896,tuft);
    turf*=1.+.177*(tuft-.5)+.189*(strokes-.5)+.132*(seed-.5);
    turf+=vec3(.076,.068,.028)*smoothstep(.72,.896,strokes);
    c=wxGrass(turf);
    break;
   }
   #endif
   float wash=washField(uv),stroke=noise(uv*3.6),dab=noise(uv*14.8);
   float patches=wash*.465+stroke*.316+dab*.219;
   float sand=mix(noise(uv*43.8),.5,smoothstep(.009,.031,px));
   float grit=mix(noise(uv*123.),.5,smoothstep(.003,.011,px))*.63+sand*.37;
   if(k==5&&sceneMode<1.5){
    float accents=.24*wash+.42*stroke+.34*sand;
    c=mix(c,vec3(.332,.445,.216)*(1.06+.16*grit),smoothstep(.367,.653,accents));
    c*=.883+.147*dab;
   }
   c*=.776+.206*patches+.226*grit;
   if(k==4)c*=1.+.125*smoothstep(.71,.86,grit)-.19*(1.-smoothstep(.14,.28,grit));
   else{c*=.572+.983*patches;c=wxGrass(c);}
   break;
  }
  case 6: case 7: case 22: case 31: case 35:{
   c*=.917+.096*noise(uv*36.);shiny=k==22?.41:.31;
   if(k==6||k==31)c+=c*vec3(.246,.225,.174)*rim;
   break;
  }
  case 52: case 53:{
   vec2 fuv=fract(stMap);float h=groupHash(floor(stMap)+vec2(f.x,17.));
   float wide=step(.51,f.x);
   vec2 edge=abs(fuv-vec2(.5,.51));
   if(edge.x<.32+.126*wide&&edge.y<.246+.072*wide){
    c=mix(vec3(.174,.224,.274),env,.61-.21*h)+vec3(.054,.041,.029)*h;
    c*=.917+.16*fuv.y;shiny=.196;
    float light=smoothstep(.617,.621,h);
    vec3 paper=mix(vec3(.983,.724,.427),vec3(.886,.815,.648),h*h);
    emit+=light*paper*(.686+.221*h)*(night+.31*dusk)*(.937+.115*fuv.y);
    if(k==53){c*=vec3(.713,.644,.618);c*=.716+.303*smoothstep(.0,.134,fract(fuv.x*14.));}
    else if(edge.x<.014||edge.y<.016){c*=.43;emit*=.22;}
   }else{
    c*=.87+.124*smoothstep(.016,.072,edge.y);
    if(k==53)c*=.7+.33*smoothstep(.002,.03,fract(stMap.x*7.));
   }
   break;
  }
  case 54:{
   vec2 stone=wp.xz*vec2(1.96,2.065);
   vec2 dd=fwidth(stone);
   vec2 off=abs(fract(stone)-.5);
   vec2 joint=smoothstep(.477-.5*dd,.499+.5*dd,off)*
              (1.-smoothstep(vec2(.022),vec2(.098),dd));
   float tint=mix(groupHash(floor(stone)),.5,smoothstep(.18,.77,max(dd.x,dd.y)));
   c*=.786+.132*tint+.041*washField(uv)+.136*granite(wp);
   c*=1.-max(joint.x,joint.y)*.186;shiny=.119;
   break;
  }
  case 55:{
   float phase=wp.y*52.+wxLand.w*11.+wp.x*13.;
   float sparkle=.5+.5*sin(phase)*(1.-smoothstep(.02,.084,fwidth(wp.y)));
   // The detached beads already have their own geometry. Separate the
   // cool rim from the lit face and preserve motion and clock coverage.
   float bead=walkLife*smoothstep(.941,.999,f.x)*(1.-smoothstep(9.,21.,dist));
   c*=.768+.362*sparkle;
   c=mix(c,c*vec3(.743,.854,.943),bead*(1.-rim));
   emit+=mix(vec3(.257,.313,.371),vec3(.986,.753,.444),night)*
         (.438+.384*sparkle+bead*(.154*rim+.116*smoothstep(.67,.93,sparkle)));
   shiny=.472;
   break;
  }
  case 56:{
   vec2 uv=stMap*vec2(140.,26.);
   float coverage=textureLod(jets,(floor(uv)+.5)/vec2(140.,26.),0.).a;
   vec2 q=fract(uv)-.5;
   float px=max(fwidth(uv.x),fwidth(uv.y));
   float dotMask=mix(1.-smoothstep(.205,.48,length(q)),.38,smoothstep(.36,1.25,px));
   float jet=dotMask*smoothstep(.15,.66,coverage);
   float sparkle=noise(vec2(wp.x*8.1,wp.y*16.56+wxLand.w*5.));
   float crest=walkLife*(1.-smoothstep(.25,.95,px))*smoothstep(.009,.232,-q.y);
   emit+=jet*vec3(1.074,1.185,1.263)*(.783+.19*sparkle+.119*crest);
   c+=vec3(.106)*(.346+.318*sin(stMap.y*126.));
   break;
  }
  case 57:{
   float foamy=windWaves(uv*3.946,wxLand.w);
   c=mix(c,env,.39)+.116*foamy;shiny=.36;
   break;
  }
 #endif
  case 8: case 38: case 49:{
   shadePane(k,r,env,rim,c,emit,shiny,alpha);
   break;
  }
  case 9: case 10: case 45:{
   float grain=.978+.059*noise(uv*83.);
   c*=grain;
   emit=c*(k==10?1.348:k==45?1.293:.859)*(night+.28*dusk+(k==10?.147:0.));
   if(k!=45){
    // Paper glows through the middle, while its cool edge holds the shape.
    emit*=mix(vec3(1.014,1.,.972),vec3(.865,.888,.941),rim);
    if(k==10){
     float row=.5+.5*cos(wp.y*221.);
     c*=1.-.036*row*row*row*row*(1.-smoothstep(.004,.015,fwidth(wp.y)));
    }
   }
   break;
  }
 #ifdef WALK_FULL_PALETTE
  case 11: case 33: case 25: case 62:{
   #ifdef NOREN
   vec4 dyedCloth=dyed(dyed(vec4(c,0.),panel0,ink0),panel1,ink1);
   c=dyedCloth.rgb;
   printed=dyedCloth.a;
   // Panel UVs follow the existing folds. Keep a shallow sleeve shadow
   // and a turned hem, fading both at range and under the ink.
   if(k==33){
    vec2 edge=min(abs(stMap),abs(1.-stMap));
    vec2 hem=(1.-smoothstep(vec2(.004),vec2(.026,.019),edge))*
             (1.-smoothstep(vec2(.011),vec2(.048),fwidth(stMap)));
    float pole=1.-smoothstep(.0,.136,abs(stMap.y));
    c*=1.-(.057*max(hem.x,hem.y)+.086*pole)*(1.-.73*printed);
   }
   #endif
   vec2 fiber=k==33?stMap*vec2(17.,23.):uv*39.;
   float wash=(noise(fiber)-.5)*(1.-smoothstep(.28,1.,length(fwidth(fiber))));
   if(k==76||k==62){
    c*=.978+.045*wash;
    c+=vec3(.033,.029,.024)*rim;
   }else c*=.976+.059*wash;
   break;
  }
  case 74:{
   c=wxLeaf(c,wp,n.y,night,0.,0.);
   n=normalize(n+vec3(.0,.51,.0));
   break;
  }
  case 75: case 76:{
   vec2 v=stMap;
   float reed=wp.y;
   float antialias=max(.0,1.-smoothstep(.002,.021,fwidth(reed)));
   if(k==75){
    // UVs are in metres. Filter each thread direction on its own projected
    // footprint before its frequency reaches half a cycle per pixel.
    vec2 cycles=stMap*vec2(200.,50.);
    vec2 visible=1.-smoothstep(vec2(.225),vec2(.486),fwidth(cycles));
    vec2 thread=sin(6.2831853*cycles)*visible;
    float detail=1.-smoothstep(.32,1.1,length(fwidth(wp.xz*254.)));
    c*=.982+.036*noise(wp.xz*18.3)+.152*(noise(wp.xz*254.)-.5)*detail;
    c*=1.+dot(thread,vec2(.074,.034));
   }else{
    c*=.924+.166*noise(uv*36.);
    c*=.931+.069*sin(reed*427.5)*antialias;
    emit+=c*(.732*night+.119*dusk);
   }
   break;
  }
  case 77:{
   c*=.956+.091*noise(uv*138.);
   break;
  }
  case 78:{
   c*=.758+.254*granite(wp)+.054*noise(uv*34.);
   float fine=noise(uv*164.);
   c*=.914+.146*fine;
   shiny=.147;
   break;
  }
  case 79: case 80: case 81:{
   float p=noise(wp.xz*163.)*.57+noise(wp.xy*217.)*.43;
   c*=.913+.123*p+.043*noise(stMap*91.);
   shiny=k==80?.027:(k==79?.461:.214);
   break;
  }
  case 63:{
   c*=.935+.07*noise(uv*51.)+.038*sin(wp.x*64.);
   break;
  }

  case 66:{
   float t=wxLand.w;
   c*=.904+.178*noise(wp.xz*13.9+t*.328);
   n=normalize(n+vec3(.058*sin(wp.x*89.+t*3.),0.,.061*cos(wp.z*112.+t*6.66)));
   r=reflect(d,n);shiny=.31;
   break;
  }
  case 67: case 73:{
   float pt=noise(uv*vec2(2.,652.));
   c*=.93+.131*pt;
   c=mix(c,env,.091+.102*rim);
   shiny=k==67?.54:.17;
   break;
  }
  case 68:{
   vec2 g=stMap*vec2(37.,11.);
   g.x+=.5*mod(floor(g.y),2.);
   float arc=length(fract(g)-vec2(.5,.307));
   float edge=smoothstep(.316,.519,arc)*(1.-smoothstep(.526,.64,arc));
   c*=.847+.155*noise(uv*66.)+.126*edge;
   shiny=.47;
   break;
  }
  case 69:{
   vec2 stone=wp.xz*vec2(1.994,2.968);
   if(wp.x>3.17&&abs(wp.z)<3.22)stone=wp.xz*vec2(3.32,3.32);
   vec2 off=abs(fract(stone)-.5);
   vec2 wd=.67*fwidth(stone);
   vec2 line=smoothstep(vec2(.497)-wd,vec2(.5)+wd,off);
   line*=1.-smoothstep(vec2(.005),vec2(.043),wd);
   c*=.731+.062*groupHash(floor(stone))+.197*granite(wp);
   c*=1.-max(line.x,line.y)*.161;shiny=.094;
   break;
  }
  case 70:{
   c*=.89+.192*noise(uv*46.);
   shiny=.523;
   break;
  }
  case 72:{
   emit+=c*1.31;
   break;
  }
  case 26: case 44:{
   shiny=.168;
   break;
  }
  case 40:{
   vec2 t=(abs(n.y)>.76?wp.xz:vec2(wp.x+wp.z,wp.y))*vec2(4.6,12.4);
   vec2 width=.61*fwidth(t);
   t.x+=.5*mod(floor(t.y),2.);
   vec2 joint=abs(fract(t+.5)-.5);
   vec2 line=(1.-smoothstep(vec2(.006,.013)-width,vec2(.027,.058)+width,joint))*
             (1.-smoothstep(vec2(.022,.047),vec2(.091,.182),width));
   c*=.89+.17*mix(hash(floor(t)),.5,smoothstep(.16,.49,max(width.x,width.y)));
   c=mix(c,vec3(.65,.578,.494),.427*max(line.x,line.y));
   break;
  }
 #endif
  default:c*=.961+.082*noise(uv*18.4); break;
 }
 #endif
 // Wind-blown sand crosses the low landing. Use the same world-space
 // colour, normal, ambient term and rain response on both sides of the join.
 float strandCover=0.;
 #ifdef WALK_FULL_PALETTE
 if(abs(waterY+14.55)<.01&&wp.x< -45.){
  // Desaturate the exposed slope, keeping the authored flowering clumps.
  if(k==5&&n.y>.6){
   float lee=1.-smoothstep(-52.,-45.,wp.x);
   c=mix(c,c*vec3(.862,.799,.823)+vec3(.016,.009,.014),lee);
  }
  if((k==24||k==5||(k==118&&f.x<.4))&&wp.x> -60.76&&wp.x< -54.85&&
     wp.y< -12.03&&(n.y>.65||(k==24&&abs(wp.y+13.04)<.022))){
   float drift=noise(wp.xz*vec2(.69,1.91));
   float ripple=noise(wp.xz*vec2(3.97,5.13));
   float grit=noise(wp.xz*44.);
   float detail=(1.-smoothstep(.008,.03,length(fwidth(wp.xz))))*(grit-.5);
   vec3 sand=vec3(.723,.657,.556)*(.934+.085*ripple+.046*drift+.082*detail);
   if(k==24&&n.y<.65){
    // Only the 13 mm lip between the apron and the last step is exposed.
    n=normalize(n+vec3(0.,3.2,0.));ao=mix(ao,.97,.87);
    c=mix(c,sand,.55);
   }
   if(k==24||k==118){
    float side=wp.x+59.4;
    float margin=side>0.?side-.53*drift-.24*ripple:-side-.22*drift;
    strandCover=1.-smoothstep(.067,.194+.36*ripple,margin);
    n=normalize(mix(n,vec3(-.047,.999,0.),strandCover));
    c=mix(c,sand,strandCover);ao=mix(ao,1.,strandCover);
    shiny=mix(shiny,.032,strandCover);
   }
   if(k==24||k==5){
    // Continue the same dune toe over the edge of the paving. Fade out
    // on the actual stair tread so the landing remains readable on foot.
    float x=wp.x+57.;
    float clump=noise(wp.xz*vec2(1.65,.72));
    float spread=x+.79*(drift-.51)+.69*(clump-.52)+.28*(ripple-.5);
    float grass=smoothstep(-.22,.54,spread+.157*detail);
    float path=smoothstep(1.41,2.16,abs(wp.z+31.5));
    float reach=(1.-smoothstep(.24,1.36+.41*drift,abs(x)))*path;
    vec3 reed=wxGrass(vec3(.47,.483,.241))*(.804+.247*ripple+.204*clump+.145*detail);
    vec3 bank=mix(sand,reed,grass);
    c=mix(c,bank,reach);
    n=normalize(mix(n,normalize(vec3(-.31*grass,1.,0.)),reach));
    ao=mix(ao,.984-.087*grass,reach);shiny=mix(shiny,.032,reach);
    strandCover=max(strandCover,reach);
   }
  }
 }
 #endif
 float daylight=max(dot(n,sun),0.);
 // Shaded faces need no PCF taps. Keep the low-sun glint, and the station
 // columns whose reflected fill depends directly on the shadow factor.
 bool needsShadow=daylight>0.||(shiny>0.&&dot(r,sun)>.81)||(sceneMode==2.&&k==1);
 float occ=needsShadow?vis(wp,n,dist):1.;
 float diff=mix(sqrt(daylight),smoothstep(-.015,.49,daylight),.419);
 bool street=sceneMode>=2.&&sceneMode<=4.&&!sheltered;
 bool puddle=street&&wxLand.y>.005&&night+dusk>.02&&n.y>.93&&wp.y<1.36&&dist<21.;
 vec3 reflected,base;
 vec3 lamps=lanterns(wp,n,puddle?vec3(d.x,-d.y,d.z):vec3(0.),reflected);
 bool room=sceneMode>=5.&&sheltered;
 if(!room){
   vec3 bounce=mix(vec3(.699,.742,.854),vec3(.647,.568,.656),tw)*(.81+.188*n.y)*ao;
   vec3 key=mix(vec3(.557,.529,.426),vec3(.953,.699,.34),tw);
   vec3 tint=bounce+key*(occ*diff*(.752+.248*ao));
   tint=mix(tint,vec3(.154,.214,.333)*(.844+.131*n.y+.471*diff*occ)*ao,night);
   base=c*(tint+lamps);
   if((sceneMode==3.||sceneMode==4.)&&wp.y<11.2){
     float under=1.-smoothstep(.11,.569,wp.y);
     vec3 fill=vec3(.154,.157,.144)*(.9+.12*n.y);
     base+=c*fill*(.815+.129*ao)*(1.-night*.361);
     // The lantern post and projecting timber share the same amber bounce.
     // Leave the paper core legible and preserve the original black ink.
     if(!sheltered&&k!=9&&k!=10&&k!=15){
       vec3 amber=min(lamps,vec3(.56));
       base+=(.083+.202*c)*amber*night;
       // Warm spill on the timber lattice, with a blue fill from the open sky.
       float eave=1.-smoothstep(2.5,5.4,wp.y);
       base+=night*eave*(.077*c+vec3(.014,.016,.021)+.087*amber);
     }
     if(!sheltered&&k==9&&f.x<.02&&al.r>.92&&abs(al.g-.875)<.018&&abs(al.b-.678)<.023&&wp.y>2.12&&wp.y<2.79){
       float paper=1.-smoothstep(.27,1.,length((stMap-.5)*vec2(1.35,1.93)));
       vec3 shade=mix(vec3(.916,.514,.256),vec3(1.211,.961,.662),paper);
       emit=mix(emit,shade*.879,night*.89);
       base*=1.-night*(.421-.158*paper);
     }
     if(wp.y>=-.2)base*=1.-.093*under*(1.-max(n.y,0.));
     if(k==9&&f.x>.15)emit*=.49+.292*f.x;
   }
 }
 if(room){
   // Bounce from the paper screens and overhead lamps stays on in the evening.
   float keySide=.5+.5*dot(n,normalize(vec3(-.446,.621,.46)));
   vec3 local=roomLight*(.746+.162*n.y+.161*keySide)*(.288+.712*ao);
   local*=1.-night*.169;
   local+=vec3(.23,.197,.149)*diff*occ*(1.-night);
   base=c*(local+lamps*.74);
   if(k==10||k==45||k==9){
     emit=c*(k==10?.411:k==45?.5:.142)*(1.+.41*night);
   }
   if(k==84){emit=c*.74;}
   if(k==83){
     float hot=.76+.24*smoothstep(.0,.25,stMap.y);
     base+=c*vec3(.43,.31,.145)*hot;
   }
   if(k==86){base=c*(.883+.093*ao)+vec3(-.013,.003,.026);}
   if(k==38){
    // The original glass opacity is kept for the walking and native passes.
    alpha=.052+.28*rim;emit=vec3(.1,.16,.23)+vec3(.041,.046,.052)*rim;
   }
   if(k==8)emit+=c*.123;
   #ifdef WALK_FULL_PALETTE
   if(k==6||k==22||k==31||k==7||k==79||k==81||k==85||k==67){
    // Same two painted window directions as the original interiors. The
    // difference is in the shape and tint, not in additional light energy.
    float keyFace=max(dot(r,normalize(vec3(.28,.71,.355))),.0);
    float sideFace=max(dot(r,normalize(vec3(-.7,.378,.329))),.0);
    float strip=pow(keyFace,82.),accent=pow(sideFace,60.);
    vec3 color=vec3(.968,.823,.61);
    float stroke=strip+.67*accent+.172*rim;
    if(k==6||k==31){
     // The gold-leaf workshop uses ochre brass ink as well as literal gold.
     float foil=k==31?1.:smoothstep(.65,.88,al.r)*smoothstep(.265,.495,al.r-al.b);
     color=mix(color,vec3(1.,.841,.419),foil);
     float broad=.52*pow(keyFace,19.)+.34*pow(sideFace,17.);
     stroke=mix(stroke*.92,broad+.149*rim+.078,foil);
    }else if(k==22||k==81){
     color=vec3(.988,.938,.857);
     stroke=.78*strip+.41*accent+.122*rim;
    }else if(k==79){
     stroke=.64*pow(keyFace,43.)+.34*accent+.128*rim;
    }else if(k==7||k==67){
     color=vec3(.869,.869,.875);
     stroke=.66*pow(keyFace,45.)+.42*accent+.136*rim;
    }
    base+=shiny*color*stroke;
   }
   #endif
 }else if(sheltered){
  base+=c*vec3(.243,.19,.129)*(.65+.35*ao)*(1.+night*.107);
  if(k==9)emit+=c*vec3(.12,.09,.07);
  if(sceneMode==4.&&wp.x< -26.){
   vec2 tea=wp.xz-vec2(-29.945,40.688);
   #ifdef WALK_FULL_PALETTE
   // Contact detail for the two guest mats, bowls and workshop in Soyu.
   // Coordinates are in the same local frame as soyutea() in higashi.py.
   vec2 p=tea-vec2(1.072,-5.441);
   if(tea.y< -3.64&&wp.y<.368){
    float guest=clamp(round((-tea.y-4.459)/.856),0.,1.);
    vec2 seat=tea-vec2(-1.315,-4.459-.856*guest);
    vec2 cup=seat-vec2(.657,.212);
    vec2 dish=seat-vec2(.672,-.007);
    if(k==75){
     float oc=.58*(1.-smoothstep(.249,.324,max(abs(p.x),abs(p.y))));
     oc+=.43*(1.-smoothstep(.084,.178,length(p-vec2(-.368,.047))));
     oc+=.45*(1.-smoothstep(.076,.146,length(p-vec2(.471,-.199))));
     oc+=.34*(1.-smoothstep(.033,.094,length(p-vec2(.073,-.512))));
     oc+=.28*(1.-smoothstep(.013,.05,length(p-vec2(.277,.373))));
     oc+=.37*(1.-smoothstep(.026,.074,length(p-vec2(.241,.497))));
     oc+=.32*(1.-smoothstep(-.02,.06,max(abs(seat.x)-.264,abs(seat.y)-.282)));
     oc+=.40*(1.-smoothstep(-.014,.031,max(abs(tea.x+.414)-.071,abs(tea.y+5.619)-.179)));
     oc+=.31*(1.-smoothstep(-.014,.056,max(abs(tea.x+1.39)-.069,abs(tea.y+3.921)-.146)));
     oc+=.63*(1.-smoothstep(.027,.081,length(cup-vec2(.005,.003))));
     oc+=.67*(1.-smoothstep(.031,.079,length(dish)));
     float corner=min(min(tea.x+1.802,1.827-tea.x),min(tea.y+7.646,-tea.y-3.653));
     oc+=.19*(1.-smoothstep(.012,.413,corner));
     base*=1.-min(oc,.74);
    }else if(k==79){
     if(wp.y>.216&&wp.y<.241&&length(dish)<.078){
      float ring=length(dish);
      base*=.303+.693*smoothstep(.022,.044,ring);
      base+=vec3(.24,.255,.235)*smoothstep(.992,1.,cos(412.*ring))*smoothstep(.044,.066,ring);
     }
     if(length(cup)<.057&&abs(wp.y-.264)<.002){
      float ring=length(cup);
      base*=.955-.221*smoothstep(.041,.054,ring);
      base+=vec3(.076,.086,.041)*smoothstep(.026,.051,ring)*smoothstep(.333,.867,noise(cup*550.));
     }
    }
   }else if(tea.y> -3.55){
    vec2 table=tea-vec2(-.411,-1.775);
    vec2 board=tea-vec2(-.662,-1.129-.812*clamp(round((-tea.y-1.129)/.812),0.,1.));
    if(k==1&&wp.y>.736&&wp.y<.747&&abs(table.y)<1.225&&abs(table.x)<.536){
     float shadow=.34*(1.-smoothstep(-.012,.023,max(abs(board.x)-.148,abs(board.y)-.214)));
     shadow+=.6*(1.-smoothstep(.036,.092,length(table-vec2(.072,.268))));
     shadow+=.46*(1.-smoothstep(-.016,.041,max(abs(board.x)-.109,abs(board.y+.298)-.042)));
     shadow+=.43*(1.-smoothstep(-.021,.038,max(abs(table.x+.037)-.346,abs(table.y+.881)-.247)));
     base*=1.-min(.74,shadow);
    }else if(k==25&&wp.y>.741&&wp.y<.749){
     float shadow=.58*(1.-smoothstep(.021,.046,length(board-vec2(-.013,.005))));
     shadow+=.36*(1.-smoothstep(.001,.011,max(abs(board.x+.009)-.108,abs(board.y+.137)-.005)));
     base*=1.-shadow;
    }
    float bay=1.-smoothstep(.417,1.947,length(tea-vec2(-1.824,-1.62)));
    base+=c*vec3(.168,.13,.066)*bay*(.71+night*.24)*ao;
    if(k==81&&wp.y<.898){
     base*=.58+.27*n.y;
     base+=vec3(.54,.50,.437)*pow(max(0.,dot(r,normalize(vec3(-.61,.22,.77)))),8.);
    }
   }
   if(k==80){
    vec3 window=normalize(vec3(-.493,.788,.373));
    base*=.886+.263*max(dot(n,window),0.);
    base+=c*.088*rim;
   }
   if(k==6||k==79||k==81||k==22){
    vec3 sideLight=normalize(vec3(.78,.358,-.55));
    float glint=pow(clamp(dot(r,sideLight),0.,1.),k==81?15.:93.);
    float glint2=pow(clamp(dot(r,normalize(vec3(-.73,.67,-.29))),0.,1.),107.);
    float horizontal=1.-abs(n.y);
    float curved=.645+.251*n.x+.136*n.z;
    vec3 warm=vec3(1.,.804,.531);
    float rad=length(p);
    if(k==6){
     float sheen=.266*(1.-smoothstep(.01,.213,abs(r.y-.153)));
     float strip=.77*smoothstep(.385,.934,r.z)*(1.-smoothstep(.024,.163,abs(r.x+.37)));
     base*=.706+.26*n.y+.19*step(0.,r.y);
     base+=warm*(sheen+strip+.051*rim)*horizontal;
     if(rad<.21)base*=mix(.413,1.,smoothstep(.221,.324,wp.y));
    }else base*=mix(1.,curved,horizontal*(k==81?.47:.29));
    base+=(vec3(1.,.902,.74)*glint+.63*warm*glint2)*(k==81?.105:k==6?.965:.513);
    if(wp.y>.19&&wp.y<.266)base*=.738+.262*smoothstep(.209,.263,wp.y);
   }
   #endif
   if(k==9&&tea.y< -5.5){
    emit*=.48;
    base*=.93+.085*smoothstep(.25,1.6,wp.y);
   }
   if(k==10&&tea.y< -8.2)emit+=vec3(.64,.26,.042);
   if(tea.y< -3.6){
    float wash=1.-smoothstep(.132,1.436,length(tea-vec2(-1.455,-6.674)));
    base+=c*vec3(.166,.139,.102)*wash*(.72+night*.376);
   }
  }
 }
 if(sceneMode==2.){
  vec3 local=vec3(abs(wp.x)-6.92,wp.y,wp.z);
  if(abs(wp.x)<12.3&&abs(wp.z)<5.4&&wp.y>0.1){
   float inside=1.-smoothstep(2.1,3.9,length(local.xz));
   float beam=(.197+.52*max(n.z,0.)+.28*abs(n.x));
   float fromBelow=.33+.67*max(dot(n,normalize(vec3(.04,-1.,.38))),0.);
   float glow=1.1*(.79+beam*beam)*(.72+.26*sin(wp.y*.501+1.11));
   float cone=sin(atan(local.x,local.z)*2.+.813);
   cone=.64+.356*cone*cone;
   float eave=smoothstep(8.74,11.4,wp.y);
   if(k==1){
    vec3 bright=vec3(1.,.817,.628)*(.152+.161*beam+.077*(1.-occ));
    base+=bright*c*ao*(1.-night);
    vec3 golden=vec3(1.48,1.031,.511)*(1.07*glow*inside*cone*(1.-.48*eave)+eave*(fromBelow+.25)*.928);
    base+=golden*c*ao*(night+.304*dusk);
   }else if(k==7||k==39||k==6)base+=vec3(.655,.448,.219)*c*inside*(.7+.31*abs(n.y))*night;
  }
  if(wp.z< -5.6&&wp.y>5.52&&(k==7||k==38)){
   float pic=.5+.304*sin(wp.x*.318)+.185*cos(wp.z*.31);
   base+=vec3(.393,.503,.487)*pic*night*(k==7?.91:.424);
  }
  if(wp.z< -70.2&&abs(wp.x)<14.5&&wp.y<9.85){
   base+=c*vec3(.617,.472,.328)*(night+.24*dusk);
  }
 }
 if(sceneMode==5.&&!sheltered&&abs(wp.x)<18.1&&wp.z> -54.&&wp.z<37.){
   float aisle=(1.-smoothstep(3.11,5.71,abs(wp.x)))*(1.-smoothstep(5.64,7.441,wp.y));
   float inside=smoothstep(2.375,4.261,abs(wp.x))*(1.-smoothstep(3.37,4.53,wp.y));
   float hall=clamp(inside+aisle,0.,1.)*smoothstep(-53.5,-50.,wp.z)*(1.-smoothstep(35.,36.75,wp.z));
   vec3 bake=mix(vec3(.324,.278,.204),vec3(.413,.341,.246),inside);
   bake*=1.+.134*n.y+.082*sin(wp.z*2.265)*cos(wp.x);
   bake+=night*vec3(.188,.174,.132);
   base+=hall*c*bake*(.41+.59*ao);
   if(k==10){emit+=vec3(.261,.157,.016)*(1.-night*.831);base*=vec3(1.01,.928,.833);}
   if(k==63){base=c*vec3(1.27,1.26,1.21)*(.92+.08*ao)*(1.-.58*night);}
   #ifdef WALK_FULL_PALETTE
   if(k==66||k==67||k==68||k==69||k==70||k==73){
    vec3 local=normalize(vec3(cos(wp.x*2.31)*.56,.913,sin(wp.z*2.08)*.71));
    float glint=pow(max(.0,dot(r,local)),k==69?28.:73.);
    float strip=sin(r.z*4.61+wp.z*2.2)*.36+sin(r.x*2.67+wp.x)*.62;
    float polish=k==69?.14:(k==68?.66:.531);
    float sheen=pow(max(.0,r.y),2.);
    base+=vec3(1.,.833,.684)*polish*(.57*glint+.348*sheen*max(.0,strip)+rim*.164);
    if(k==70)base+=vec3(.121,.221,.271)*(.573+(1.-ndv)*.43);
   }
   #endif
 }
 if(shiny>0.){
  float spec=pow(max(0.,dot(r,sun)),k==22?118.:47.);
  base+=shiny*(.24*env*(.157+.743*rim)+vec3(1.,.87,.724)*spec*occ*(1.-night*.645));
 }
 // Read the support-height mask only on horizontal tabletops, work mats
 // and trays. Matching the receiver height keeps the dishes' own paint intact.
 if(tableCoords[0].x>0.&&n.y>.941&&dist<8.&&
    (${contactKinds.map(k=>"k=="+k).join("||")})){
   float contact=supportShadow(wp,k)*(1.-smoothstep(4.5,8.,dist));
   base*=1.-contact*(vec3(.149,.16,.168)+contact*vec3(.053,.057,.058));
 }
 if(k==8||k==38)emit+=paneRain(wp,n,dist);
 if(!sheltered&&wxLand.x+wxLand.y>=.001&&n.y>=.09&&
    k!=8&&k!=10&&k!=9&&k!=15&&k!=37&&k!=38&&k!=45&&k!=46&&k!=26&&k!=44&&k!=33&&k!=55&&k!=56&&k!=57){
   bool arcade=sceneMode==5.&&abs(wp.x)<=17.9&&wp.y<=5.98&&wp.z>=-52.12&&wp.z<=36.28;
   bool concourse=sceneMode==2.&&wp.y<=9.&&((wp.z<=5.12&&abs(wp.x)<=12.1)||wp.z< -5.2||abs(wp.x)>=9.52);
   if(!arcade&&!concourse){
    float porous=(k==5||k==27||k==118)?.76:k==24?.76*strandCover:(k==4||k==12)?.48:
                 (k==1||k==58||k==59||k==2)?.24:0.;
    vec3 glow=vec3(0.);
    if(puddle)glow=min(vec3(.43,.32,.217),.435*reflected+.197*lamps)*
                   (night+.42*dusk)*(1.-smoothstep(12.,21.,dist));
    base=walkGround(base,wp,n,night,dusk,porous,glow);
   }
 }
 // Kenrokuen's snow-support fans use slender five-sided straw cords.
 // On the near-vertical spans the ordinary ground slope rejects nearly all
 // snow. Catch an uneven white bead along the windward side of each cord.
 if(inkLayer==4&&k==13&&wp.y>1.22&&al.r>.49&&wxLand.x>.018){
   float side=clamp(.54+.56*n.y+.21*dot(n.xz,vec2(.832,.555)),0.,1.);
   float tuft=noise(wp.xz*2.11+wp.y*vec2(.771,-1.491));
   float fibre=smoothstep(.246,.769,.536*tuft+.464*side+.106*wxLand.x);
   float snow=smoothstep(.018,.731,wxLand.x)*(.187+.757*fibre)*(.676+.324*walkCover);
   vec3 frost=mix(vec3(.782,.862,.974),vec3(.911,.803,.747),dusk);
   frost=mix(frost,vec3(.167,.211,.294),night)*(.817+.102*ao+.106*side);
   base=mix(base,frost,snow);
 }
 if(inkLayer==2&&k==15)base=mix(base,c*(.924-.32*night),.51);
 #ifdef NOREN
 // Preserve the original shop lettering value under deep eaves.
 base=mix(base,c*(.924-.32*night),.46*printed);
 #endif
 if(k==91){
   float light=.844+.136*noise(wp.xy*13.)+.021*noise(wp.xy*91.);
   base=al.rgb*light*(.771+.082*ao);
   emit=(.107+night*.817+dusk*.366)*al.rgb;
 }
 if(k==89){
   float t=wxLand.w;
   float a=noise(stMap*vec2(41.,7.)-vec2(.0,t*5.1))*.633
          +noise(stMap*vec2(18.,6.)-vec2(.04*t,t*2.34))*.367;
   float foam=smoothstep(.6,.98,stMap.y);
   alpha=clamp(.297+a*.625+.192*foam,.19,.87);
   base=mix(vec3(.167,.379,.45),vec3(.89,.973,1.),.161+.518*a+.268*foam)*(.997-.593*night);
   emit=vec3(.065,.091,.113)*a;
 }
 if(k==88){
   vec2 coord=stMap;
   vec2 v=vec2(dot(wp.xz,vec2(.89,.37)),wp.y);
   float t=wxLand.w*.297;
   float fog=noise(v*vec2(2.64,1.37)-vec2(.19,t*1.84));
   fog=.72*fog+.28*noise(v*vec2(3.79,3.71)+vec2(-t*.317,-t*3.77));
   float fall=1.-smoothstep(.23,.51,abs(coord.x-.5+.076*sin(v.y*4.-t)));
   float fade=smoothstep(.0,.193,coord.y)*(1.-smoothstep(.26,.91,coord.y));
   alpha=smoothstep(.21,.83,fog)*fall*fade*.156;
   base=vec3(.99,.964,.94)*(1.-.29*night);emit=vec3(0.);
 }
 if(alpha>.999){
   if(sheltered)alpha=201./255.;
   else if(walkCover<.30)alpha=225./255.;
   else if(sceneMode==5.&&abs(wp.x)<=17.9&&wp.y<=5.98&&wp.z>=-52.12&&wp.z<=36.28)alpha=225./255.;
   else if(sceneMode==2.&&wp.y<=9.&&((wp.z<=5.12&&abs(wp.x)<=12.1)||wp.z< -5.2||abs(wp.x)>=9.52))alpha=235./255.;
 }
 #ifdef TRACK_MOTION
   alpha=trackedAlpha(alpha,wp);
 #endif
 o=vec4(fogAt(base+emit,d,dist),alpha);
 #endif
}`;
