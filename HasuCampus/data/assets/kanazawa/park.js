import {readAsset,installMeshes,grassRuns} from "./jobs.js";
import {motion,motionOutput} from "./walk-motion.js";
import {makeLightRig} from "./lighting.js";
import {climate,weatherShader} from "../climate.js";
import {attachWeather,groundWeather} from "./weathering.js";
import {lookoutSound} from "./acoustics.js";
import {joinSummit,groundProbe,openFit,groundShade} from "./utatsu-ground.js";
// Kanazawa. Local +X is right of bearing 242 degrees, +Z points inland.
// World-space surfaces, shared campus renderer and DXR depth buffer.
const climateSource=`
precision highp float;
${weatherShader}
`;
const skyLight=`
uniform vec3 sun;
uniform float dusk,night,dawn,clock;
float sat(float a){return clamp(a,0.,1.);}
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.103,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float fbm(vec2 p){float a=.5,v=0.;for(int i=0;i<5;i++){v+=noise(p)*a;p=mat2(1.62,1.18,-1.18,1.62)*p+7.41;a*=.5;}return v;}
vec3 horizon(vec3 d){
 float s=pow(max(0.,dot(d,sun)),5.);
 vec3 h=mix(vec3(.74,.884,.936),vec3(1.05,.761,.647)+s*vec3(.24,.182,.081),dusk);
 h=mix(h,vec3(1.,.804,.796),dawn);
 return mix(h,vec3(.083,.113,.20),night);
}
vec3 sky(vec3 d){
 float up=sat(d.y);
 float nearSun=max(0.,dot(d,sun));
 vec3 hi=mix(vec3(.205,.643,.907),vec3(.373,.692,.727),dusk);
 hi=mix(hi,vec3(.419,.614,.808),dawn);
 hi=mix(hi,vec3(.019,.039,.133),night);
 vec3 col=mix(horizon(d),hi,1.-exp(-up*5.6));
 vec2 p=d.xz/(up+.045)+vec2(clock*.002,0.);
 float h=fbm(p*vec2(1.63,2.34)+.35*fbm(p*2.2));
 float clouds=smoothstep(.445,.73,h)*smoothstep(.012,.165,up);
 vec3 cloud=mix(vec3(.99,.998,1.),mix(vec3(1.,.752,.67),vec3(1.,.945,.86),up*1.9),dusk);
 col=mix(col,mix(cloud,vec3(.157,.174,.265),night),clouds*(1.-.61*night));
 float a=length(d-sun);float glow=exp(-a*6.8)+.37*exp(-a*2.8);
 col+=vec3(1.,.78,.43)*glow*(.136+.302*dusk+.18*dawn)*(1.-night);
 col+=vec3(1.,.96,.79)*(1.-smoothstep(.014,.0164,a))*(1.-.78*night);
 if(night>.1){
  vec2 s=d.xz/(1.06+d.y)*354.;
  col+=vec3(.76,.86,1.)*smoothstep(.991,1.,hash(floor(s)))*(1.-smoothstep(.055,.26,length(fract(s)-.5)))*smoothstep(.03,.3,up);
 }
 return wxSky(col,d,night,dusk);
}
`;
export const common=climateSource+groundWeather+skyLight;

// Keep the common campus weather and street shaders intact. The summit has
// porous clay, pitched boards and a stone lip rather than an asphalt mirror.
const parkWeather=`
// Shadows at ground contact follow the imported plinths and the curved sill.
uniform highp sampler2D parkShade;
uniform float parkLife;
float parkFilm=0.;
vec2 contactAt(vec3 p){
 vec2 uv=(p.xz+vec2(11.,4.5))/vec2(16.,8.);
 float fade=smoothstep(.0,.038,min(min(uv.x,uv.y),min(1.-uv.x,1.-uv.y)));
 if(fade<=.001||abs(p.y)>.28)return vec2(0.);
 return textureLod(parkShade,uv,0.).rg*fade*(1.-smoothstep(.067,.28,abs(p.y)));
}
vec3 parkGround(vec3 c,vec3 p,vec3 n,float night,float dusk){
 if(n.y<.09||wxLand.x+wxLand.y<.001)return c;
 float up=smoothstep(.195,.836,n.y);
 float wet=wxLand.y*up;
 if(wet<.002&&wxLand.x<.002)return c;
 float broad=wxNoise(p.xz*.89+p.y*1.2);
 float grain=wxNoise(p.xz*6.31+broad*.35);
 float basin=smoothstep(.47,.81,.81*broad+.31*grain);
 vec3 v=cameraPosition-p;
 float dist=max(.01,length(v));
 float edge=1.-clamp(abs(dot(v/dist,n)),0.,1.);
 vec3 sheen=mix(vec3(.52,.674,.801),vec3(.85,.659,.538),dusk);
 sheen=mix(sheen,vec3(.11,.146,.245),night);
 float film=basin*mix(.28,1.,parkFilm)*(1.-smoothstep(.06,.29,wxLand.x));
 c*=1.-wet*mix(.185,.351,.64*basin+.36*parkFilm);
 c=mix(c,sheen,wet*film*(.106+.59*edge*edge*edge));
 // Jitter the centre and lifetime inside each oblique world-space cell.
 // Rings expire before touching the edge and only form in wet hollows.
 if(wxAir.z>.012&&parkFilm>.12&&dist<13.&&basin>.04){
   vec2 cell=mat2(.8,.6,-.6,.8)*p.xz*1.76;
   vec2 id=floor(cell);
   float seed=wxRandom(id);
   float life=wxLand.w*(1.27+.55*seed)+seed*41.;
   float age=fract(life);
   vec2 jitter=vec2(wxRandom(id+floor(life)*.853),wxRandom(id.yx+floor(life)*.709+2.7));
   vec2 q=fract(cell)-.33-.34*jitter;
   float radius=.017+.243*age;
   float band=.011+.0015*dist;
   float ripple=1.-smoothstep(.003,band,abs(length(q)-radius));
   float amp=wet*wxAir.z*film*parkFilm*smoothstep(.26,.59,jitter.x);
   amp*=smoothstep(0.,.09,age)*(1.-age)*(1.-smoothstep(7.,13.,dist));
   c+=sheen*(.31*ripple*amp);
 }
 if(wxLand.x>.002){
  // A settled layer is continuous under moonlight. Keep the fine crystal
  // strokes in the colour, away from the threshold controlling coverage.
  float flank=.5-.5*dot(n.xz,vec2(.886,.463));
  float drift=.113*(broad-.5)+.068*(grain-.5)+.053*(flank-.5);
  float depth=wxLand.x+drift-.047*parkFilm;
  float layer=smoothstep(.037,.403,depth)*up;
  if(layer>.002){
   float detail=.5;
   if(dist<32.)detail=mix(wxNoise(mat2(39.,-18.,28.,57.)*p.xz+.56*grain),.5,smoothstep(19.,32.,dist));
   float lum=dot(c,vec3(.26,.6,.14));
   vec3 powder=mix(vec3(.547,.66,.831),vec3(.899,.932,.977),smoothstep(.054,.66,lum));
   powder=mix(powder,powder*vec3(1.067,.935,.94),dusk);
   float warmth=max(c.r-.74*c.b,0.);
   vec3 moon=vec3(.191,.259,.398)+lum*vec3(.46,.491,.519);
   moon+=vec3(.442,.195,.063)*warmth;
   powder=mix(powder,moon,night);
   powder*=1.+.069*(grain-.5)+.091*(detail-.5)+.075*(broad-.5);
   powder*=1.-wxPrint(p)*vec3(.456,.369,.266);
   powder*=1.-(1.-up)*(.246-.114*flank);
   c=mix(c,powder,layer*.932);
  }
 }
 return c;
}
#define wxGround parkGround
`;
const summit=climateSource+parkWeather+groundWeather+skyLight+`
 // Low sun transmits through cut grass, with a cooler sky fill in the
 // rail shadows. Use one response on turf, imported blades and new sprigs.
 vec3 grassLight(vec3 c,float direct,float tip){
   float sky=1.-direct;
   float bright=1.-.69*wxAir.x;
   vec3 ambient=vec3(.062,.089,.093)*(.35+.65*sky);
   vec3 honey=mix(vec3(.091,.099,.047),vec3(.247,.178,.061),dusk);
   honey=mix(honey,vec3(.173,.162,.091),dawn);
   vec3 gain=ambient+honey*bright*(.83+.17*direct+.29*tip);
   gain+=vec3(.055,.07,.066)*wxAir.x;
   vec3 day=c+gain*max(vec3(.0),1.-.66*c);
   vec3 moon=c*vec3(1.089,1.134,1.16)+vec3(.027,.042,.073)*(.8+.46*tip);
   return mix(day,moon,night);
 }
`;
const vertex=`
in vec4 parkTone;
#if CATEGORY==0
uniform vec4 wxWind,wxLand;
uniform vec4 motionFrame,motionWind;
out vec4 priorPart;
vec2 bladeOffset(vec3 p,float t,vec2 wind){
 float phase=dot(p.xz,vec2(1.41,.71))-t*2.07;
 float bend=.45+.42*sin(phase)+.21*sin(phase*2.45+p.z);
 return wind*max(0.,p.y-.009)*.37*bend;
}
#endif
out vec3 wp,nrm;
out vec4 color;
void main(){
 vec4 p=modelMatrix*vec4(position,1.);
 #if CATEGORY==0
 priorPart=vec4(p.xyz,0.);
 if(parkTone.a==20.||parkTone.a==21.){
   if(motionFrame.w>.5){
    priorPart.xz+=bladeOffset(p.xyz,motionFrame.z,motionWind.xy);
    priorPart.w=1.;
   }
   p.xz+=bladeOffset(p.xyz,wxLand.w,wxWind.xy);
 }
 #endif
 wp=p.xyz;nrm=mat3(modelMatrix)*normal;color=parkTone;
 gl_Position=projectionMatrix*viewMatrix*p;
}`;
const fragment=summit+motion+`
in vec3 wp,nrm;
in vec4 color;
uniform sampler2D relief,atlas,canopy;
uniform mat4 lightMatrix;
out vec4 o;
float shadow(vec3 p,float levelGround){
 vec3 st=(lightMatrix*vec4(p,1.)).xyz*.5+.5;
 if(any(lessThan(st,vec3(.001)))||any(greaterThan(st,vec3(.999))))return 1.;
 // The orthographic depth of a level receiver varies across the filter
 // footprint. At sunset a one-texel step spans about 11 cm of lawn.
 vec2 size=vec2(textureSize(relief,0));
 float rise=levelGround*28./94.9*sqrt(max(0.,1.-sun.y*sun.y))/max(.06,sun.y);
 float a=0.;
 vec2 v=vec2(.67,.74);
 for(int i=0;i<12;i++){
  v=mat2(-.737369,.67549,-.67549,-.737369)*v;
  vec2 hit=st.xy+v*sqrt(float(i)+.5)*.000207;
  float sampleY=(floor(hit.y*size.y)+.5)/size.y;
  float depth=st.z+(sampleY-st.y)*rise;
  a+=step(depth-.00052,textureLod(relief,hit,0.).x);
 }
 float leaves=0.;
 for(int i=0;i<5;i++){
  v=mat2(-.737369,.67549,-.67549,-.737369)*v;
  leaves+=step(st.z-.00078,textureLod(canopy,st.xy+v*sqrt(float(i)+.41)*.00069,0.).r);
 }
 float direct=mix(.314+.113*dusk,1.,leaves*.20);
 vec3 edge=abs(st-.5);
 return mix((a/12.)*direct,1.,smoothstep(.402,.497,max(max(edge.x,edge.y),edge.z)));
}
#if CATEGORY==0 || CATEGORY==2
// Continuous patches of fresh and dry growth across the mesh boundary.
// Root and tip shading live on the actual blades.
vec3 lawn(vec2 p,float tip){
 float swale=noise(p*.425+vec2(8.7,2.4))*.51+noise(p*1.41)*.29+noise(p*4.71)*.20;
 float dry=smoothstep(.36,.804,swale+noise(p*13.)*.084);
 float blade=noise(mat2(86.,-41.,17.,31.)*p+swale*4.13);
 vec3 root=mix(vec3(.204,.412,.194),vec3(.524,.582,.258),dry);
 vec3 grass=mix(root,vec3(.726,.707,.358),dry*dry*.68);
 grass*=.893+.165*blade+.115*noise(p*22.1);
 grass+=vec3(.038,.02,.006)*smoothstep(.52,.936,blade);
 grass*=.948+.236*tip;
 grass=mix(grass,vec3(dot(grass,vec3(.33,.54,.13))),.127+.13*wxSeason.y);
 return grass;
}
#endif
// Utatsu overlooks the low Kanazawa basin. Altitude, position, clear radius
// and extinction are in local metres. Only integrate mist up to the surface.
float mistVolume(vec3 v){
 vec2 z=vec2(37.2,17.9)*floor(v.y);
 float f=fract(v.y);
 return mix(noise(v.xz+z),noise(v.xz+z+vec2(37.2,17.9)),f*f*(3.-2.*f));
}
vec3 atmospheric(vec3 col,vec3 d,float r){
 // Salt spray and early morning inversion settle in the low part of town.
 // Leave the rail, lookout, maple crowns and first slope out of the veil.
 float cover=clamp(wxAir.x,0.,1.);
 float wet=clamp(1.17*wxAir.y+.46*wxAir.z+.51*wxAir.w,0.,1.);
 float start=mix(105.-36.*dawn+19.*night,32.,wet);
 if(r<=start)return col;
 float span=r-start;
 float sampled=min(span,5350.);
 float taper=mix(245.,116.,wet);
 // Slow basin fog shares a prevailing flow. Multiplying the changing wind
 // vector by the time since launch made the whole cloud bank jump on long walks.
 float seconds=wxLand.w;
 vec3 wind=vec3(.29*seconds+6.*sin(.012*seconds),0.,.14*seconds+5.*sin(.017*seconds));
 // A thin inversion drifts along the valley, slower than the higher air.
 // Use the existing eight samples and preserve the clear first slope.
 float drift=parkLife*(6.*sin(seconds*.027)+3.7*sin(seconds*.053+1.2));
 float path=0.,level=0.;
 // Stratified front-to-back steps, packed towards the viewer. Sample the
 // same world volume on silhouettes, roofs and terrain even when panning.
 for(int i=0;i<8;i++){
   float a=float(i)*.125;
   float b=a+.125;
   float t=.5*(a*a+b*b)*sampled;
   vec3 p=cameraPosition+d*(start+t);
   float bed=1.-smoothstep(-122.,88.,p.y);
   vec3 q=(p+wind)*vec3(.00148,.0074,.00148);
   float low=1.-smoothstep(-69.,-18.,p.y);
   q.x+=low*drift*.0035;
   float cells=mistVolume(q)+.34*mistVolume(q*2.79+vec3(17.6,8.93,6.331))-.67;
   float valley=1.-smoothstep(-96.,-20.,p.y);
   float layers=clamp(.284+.78*bed+(.16+.16*dawn+.10*wet)*valley+cells*(.53+.28*dawn+.31*wet),.113,1.69);
   float inversion=1.-smoothstep(10.,51.,abs(p.y+63.-cells*42.-drift*.42));
   layers+=inversion*(.072+.135*dawn+.075*wet-.047*night);
   float stepLength=(b*b-a*a)*sampled*smoothstep(0.,taper,t);
   path+=stepLength*layers;
   level+=stepLength;
 }
 float farAir=max(0.,span-sampled);
 level+=farAir;
 path+=.32*farAir;
 float mu=clamp(dot(d,sun),-1.,1.);
 float rayPhase=.75*(1.+mu*mu);
 float g=.694;
 float miePhase=(1.-g*g)/pow(max(.01,1.+g*g-2.*g*mu),1.5);
 float humid=1.+.39*dawn+.15*dusk+.106*wxSeason.y-.41*night;
 vec3 rayDepth=level*vec3(.000072,.000116,.000206)*(.956-.357*night);
 float aerosol=(.000332*humid+.000132*cover+.000326*wet)*path;
 // The rain/snow controller handles short-distance loss separately.
 vec3 extinction=exp(-rayDepth-aerosol);
 vec3 scatter=mix(vec3(.602,.76,.847),vec3(.935,.699,.596),dusk);
 scatter=mix(scatter,vec3(.943,.76,.744),dawn);
 scatter+=vec3(.057,.101,.156)*(rayPhase-.73);
 vec3 sunlit=mix(vec3(.92,.958,.988),vec3(1.,.653,.376),dusk+.5*dawn);
 scatter+=sunlit*min(.39,miePhase*(.023+.015*dusk))*(1.-.8*cover);
 scatter=mix(scatter,vec3(.123,.162,.267),night);
 float edge=smoothstep(2600.,11800.,r);
 scatter=mix(scatter,horizon(d),.92*edge);
 vec3 air=col*extinction+scatter*(1.-extinction);
 // Powder-blue slopes against the apricot-lit lower basin. The foreground
 // gets a separate tint from the distant horizon so neither flattens out.
 float lower=1.-smoothstep(-97.,-6.,cameraPosition.y+d.y*r);
 float middle=smoothstep(52.,389.,span)*(1.-smoothstep(1480.,4340.,span));
 vec3 basin=mix(vec3(.569,.719,.808),vec3(.954,.761,.687),dawn+dusk);
 basin=mix(basin,vec3(.179,.215,.342),night);
 float amount=middle*(.085+.108*lower+.055*dusk)*(1.-.41*night);
 return mix(air,basin,amount);
}
// Metres east and north of the lookout, matching the GSI ground mask.
// These broad pools are art direction, not measured lights or land-use tags.
vec2 townXY(vec2 p){
 return vec2(-.46947156*p.x+.88294759*p.y,.88294759*p.x+.46947156*p.y);
}
float urbanGlow(vec2 en){
 float station=length((en-vec2(-2420.,1140.))*vec2(.83,1.08));
 float musashi=length(en-vec2(-1710.,320.));
 float korinbo=length((en-vec2(-2160.,-930.))*vec2(1.1,.75));
 return 1.-smoothstep(152.,613.,min(station,min(musashi,korinbo)));
}
#if CATEGORY==0
vec3 fixtureLight(vec3 c,int k,vec3 p,vec3 n,vec3 view,float direct){
 bool plank=k>=6&&k<=8;
 bool metal=k==1||k==2||k==5||k==9||k==11;
 float lowSun=dawn+dusk;
 float soft=(1.-night)*(1.-.52*wxAir.x);
 float sky=.64+.36*(1.-direct);
 if(k==3||k==4){
  vec3 granite=mix(vec3(.766,.776,.795),vec3(.893,.758,.74),lowSun);
  c=mix(c,granite,soft*(.157+.129*lowSun)*sky);
 }else if(plank){
  c+=soft*vec3(.112,.073,.041)*sky;
  c=mix(c,vec3(.793,.493,.257),.128*lowSun*soft);
 }else{
  c+=mix(vec3(.058,.082,.109),vec3(.16,.13,.145),lowSun)*sky*soft;
  if(metal){
   // A narrow amber line catches the rolled rail, even at low incidence.
   float rim=1.-clamp(abs(dot(n,view)),0.,1.);
   float reach=.34+.66*max(dot(n,sun),0.);
   c+=vec3(.579,.352,.122)*soft*lowSun*direct*reach*rim*rim;
   if(k==2)c+=vec3(.165,.089,.036)*soft*dusk*(.55+.45*direct);
  }
 }
 c+=vec3(.031,.045,.073)*night;
 return c;
}
vec3 snowLip(vec3 c,int k,vec3 p,vec3 n){
 if(wxLand.x<.035)return c;
 // Material 2 is the narrow rolled handrail and post caps. Follow their
 // actual bevels as the handrail drops almost half a metre to the east.
 float cap=0.;
 if(k==2)cap=smoothstep(-.92,-.075,n.y);
 if(k==1)cap=smoothstep(.193,.64,n.y)*smoothstep(.41,.77,p.y);
 if(k>=6&&k<=8)cap=smoothstep(.394,.405,p.y);
 if(k==9||k==11)cap=smoothstep(1.104,1.127,p.y);
 if(cap<=.001)return c;
 float depth=wxLand.x+.069*(noise(p.xz*13.1)-.5);
 float ledge=smoothstep(.073,.38,depth)*cap;
 vec3 powder=mix(vec3(.843,.906,.99),vec3(.991,.870,.836),dusk);
 powder=mix(powder,vec3(.342,.427,.586),night);
 return mix(c,powder,ledge*(.823+.11*noise(p.xz*34.)));
}
#endif
void main(){
 vec3 ray=wp-cameraPosition;
 float dist=length(ray);
 vec3 d=ray/max(.00001,dist);
 vec3 n=normalize(cross(dFdx(wp),dFdy(wp)));
 #if CATEGORY==0
 n=normalize(nrm);
 #elif CATEGORY==2
 // The welded apron carries a signed trail distance in the fourth channel.
 // The untouched DEM has no vertex colours, so its default alpha is zero.
 float apron=0.,clay=0.;
 if(color.a>.5){
  apron=(1.-smoothstep(12.,16.9,max(abs(wp.x),wp.z)))*smoothstep(-9.95,-6.4,wp.z);
  float levelGround=1.-smoothstep(.06,.46,-wp.y);
  n=normalize(mix(n,normalize(mix(nrm,vec3(0.,1.,0.),.67*levelGround)),apron));
 }
 #endif
 if(dot(n,d)>0.)n=-n;
 float light=max(0.,dot(n,sun));
 float glint=pow(max(0.,dot(reflect(d,n),sun)),36.);
 float tw=dawn+dusk;
 vec3 albedo=color.rgb,emit=vec3(0.);
 float occ=1.;
 vec2 contact=vec2(0.);
 #if CATEGORY==0
 int k=int(color.w+.5);
 vec2 uv=wp.xz+vec2(.32,.62)*wp.y;
 if(k<30)occ=shadow(wp+vec3(0,.002,0),k==20||k==21?1.:0.);
 if(k==1||k==2||k==9||k==11||k==5){
   albedo=pow(max(albedo,.001),vec3(.64))*(.78+.16*noise(uv*22.));
   emit+=vec3(1.,.71,.43)*(.55*glint+.09*pow(1.-abs(dot(d,n)),3.))*(1.-night)*occ;
   if(k==2)emit+=vec3(.39,.225,.107)*dusk*occ*max(n.y,0.);
 }else if(k<16){
   albedo=pow(max(albedo,.001),vec3(.64))*(.97+.22*noise(uv*(k>=6&&k<=8?vec2(7.,122.):vec2(84.))));
   if(k==3||k==4){
    // Soft mineral flecks turn moss green near the foot of each plinth.
    float pore=noise(uv*9.8+noise(uv*3.15));
    float moss=(1.-smoothstep(.012,.131,wp.y+.027*(pore-.5)))*(.41+.47*pore);
    albedo*=mix(vec3(1.),vec3(.728,.849,.648),moss);
    albedo*=.938+.11*pore;
    parkFilm=1.;
   }else if(k>=6&&k<=8){
    // Follow each long pine board. A damp top is satin, the cut end darker.
    float grain=noise(vec2(uv.x*1.82,uv.y*43.+1.47*noise(uv*2.14)));
    float endgrain=smoothstep(.47,.94,abs(n.x));
    albedo*=mix(vec3(.94,.879,.838),vec3(1.086,1.071,1.046),grain);
    albedo*=1.-.124*endgrain;
    emit+=vec3(1.,.734,.45)*occ*glint*(.061+.095*wxLand.y)*(1.-night)*max(0.,n.y);
    parkFilm=.24;
   }
   if(k>=10)albedo*=vec3(.93,1.,1.12);
 }else if(k>=30){
   albedo=mix(vec3(.184,.40,.247),vec3(.53,.664,.256),sat(color.g*1.35))*(.77+.28*color.r);
   if(k==31)albedo*=vec3(1.4,1.17,.96);
   n=normalize(.66*n+vec3(0,.7,0));
   light=.61*max(dot(n,sun),0.)+.15;occ=1.;
   float needles=pow(max(0.,dot(sun,d)),4.)*smoothstep(.18,.56,color.g);
   emit+=albedo*vec3(.24,.174,.048)*needles*(1.-night)*(1.-.77*wxAir.x);
 }else{
   float m=dot(color.rgb,vec3(.31,.57,.12));
   float tip=(k==20||k==21)?sat((wp.y+.005)*17.):.0;
   albedo=lawn(wp.xz,tip)*(.869+.362*m);
   contact=contactAt(wp);
   float blade=smoothstep(.073,.614,tip);
   albedo*=mix(.962,1.046,blade);
   float through=pow(max(dot(sun,d),0.),4.)*(1.-.72*wxAir.x);
   emit+=albedo*vec3(.291,.17,.037)*through*blade*occ*(1.-night);
   n=normalize(mix(n,vec3(0,1,0),.74));light=max(0.,dot(n,sun));
 }
 if(night>.0)for(int i=0;i<3;i++){
   vec3 lamp=i==0?vec3(-6.59,.34,-2.02):i==1?vec3(-3.45,.34,-1.45):vec3(-.87,.92,-.48);
   vec3 l=lamp-wp;
   emit+=night*albedo*vec3(1.,.73,.355)*(.33+.35*abs(dot(n,normalize(l))))/(1.+dot(l,l)*1.25);
 }
 #elif CATEGORY==1
 float rank=floor(color.w*255./64.);
 float id=fract(color.w*255./64.);
 float roof=smoothstep(.4,.78,n.y);
 vec3 tile=mix(vec3(.219,.254,.311),vec3(.443,.404,.38),id);
 tile=mix(tile,color.rgb*.91,step(1.5,rank)*.87);
 if(id<.068)tile=vec3(.515,.271,.209);
 albedo=mix(color.rgb,tile*1.14,roof);
 vec2 side=abs(n.x)>abs(n.z)?wp.zy:wp.xy;
 vec2 grid=side/vec2(2.56,3.32)+id*14.;
 vec2 window=abs(fract(grid)-.5);
 float windowMask=(1.-smoothstep(.25,.364,max(window.x,window.y*1.3)))*(1.-roof);
 float block=hash(floor(grid)+id*45.);
 albedo*=1.-windowMask*.38;
 albedo*=.938+.117*smoothstep(-124.,-62.,wp.y);
 if(night+dusk>.0){
  vec2 en=townXY(wp.xz);
  float district=urbanGlow(en);
  float street=noise(en*.0078+5.6);
  float office=clamp(.62*district+.30*step(1.5,rank)+.16*street,0.,1.);
  float density=mix(.19,.54,office)+.20*(street-.48);
  float room=step(1.-density,block);
  // Quietly rotate a few groups of adjacent rooms, never individual
  // sub-pixel windows. Static shops remain on even across a phase wrap.
  float groupGlow=0.;
  if(parkLife>.5&&dist<4210.){
   float districtKey=hash(floor(en/76.));
   float phase=fract(wxLand.w*(.0064+.003*districtKey)+districtKey);
   groupGlow=smoothstep(.04,.12,phase)*(1.-smoothstep(.54,.64,phase));
   groupGlow*=1.-smoothstep(2650.,4210.,dist);
   room+=groupGlow*step(1.-density-.117,block)*(1.-room);
  }
  // At distance a whole floor may fit inside a pixel. Integrate into a
  // restrained band rather than letting subpixel rooms blink on every step.
  float footprint=smoothstep(1550.,4350.,dist);
  float windowLight=mix(windowMask*room,(1.-roof)*.27*(density+.117*groupGlow),footprint*.91);
  float cool=smoothstep(.46,.94,office*.74+id*.49);
  vec3 lamp=mix(vec3(1.,.722,.382),vec3(.71,.867,1.),cool);
  emit+=lamp*windowLight*((1.1+.31*office)*night+.26*dusk)*(1.+groupGlow*.108);
  emit+=mix(vec3(.94,.54,.305),vec3(.56,.68,.84),cool)*
         ((.24+.39*id+.23*street+.44*district)*night*.141*(1.-.84*roof));
 }
 emit+=vec3(.95,.78,.49)*glint*windowMask*(.36+tw*.55);
 #elif CATEGORY==2
 vec2 coord=townXY(wp.xz);
 vec2 uv=vec2(coord.x+5650.,3050.-coord.y)/8192.;
 vec4 mask=texture(atlas,uv);
 if(min(uv.x,uv.y)<0.||max(uv.x,uv.y)>1.)mask=vec4(0.);
 float forest=noise(wp.xz*.032)*.28+noise(wp.xz*.008)*.36+noise(wp.xz*.106)*.36;
 vec3 woods=mix(vec3(.121,.265,.217),vec3(.445,.579,.237),forest);
 albedo=mix(woods,vec3(.583,.564,.493),smoothstep(.04,.77,mask.b));
 if(dist<95.){
   float nearPark=1.-smoothstep(13.,33.,length(wp.xz));
   albedo=mix(vec3(.26,.433,.194)*(.82+.24*noise(wp.xz*1.35)+.13*noise(wp.xz*12.)),albedo,smoothstep(18.,78.,dist));
   albedo=mix(albedo,lawn(wp.xz,.02),nearPark);
   occ=shadow(wp+vec3(0.,.002*apron,0.),apron*(1.-smoothstep(.065,.44,-wp.y)));
 }
 float water=smoothstep(.24,.6,mask.r);
 // The city road atlas is much coarser than the curved clay footpath.
 float road=smoothstep(.14,.42,mask.g)*smoothstep(12.7,22.,length(wp.xz));
 albedo=mix(albedo,vec3(.18,.455,.54),water);
 emit+=water*vec3(.229,.248,.252)*(.6+.35*noise(wp.xz*.56+clock*.12))*(1.-night);
 albedo=mix(albedo,vec3(.524,.50,.482),road*.96);
 if(night+dusk>.0){
   float business=urbanGlow(coord);
   float spill=.13+.26*noise(wp.xz*.044)+.21*business;
   emit+=road*vec3(1.,.69,.348)*spill*(night+.12*dusk);
   emit+=mask.b*vec3(.96,.63,.476)*(.016+.084*business)*night;
 }
 if(dist<94.)albedo*=1.-mask.a*.42;
 // Use one continuous material across the original lawns, their extensions
 // and the trail on the slope. Filter the irregular lip at glancing angles.
 if(abs(wp.x)<42.&&wp.z> -10.&&wp.z<38.){
   vec2 uv=wp.xz;
   if(apron>0.){
    float pigment=dot(color.rgb,vec3(.31,.57,.12));
    vec3 turf=lawn(uv,0.)*(.869+.362*pigment);
    albedo=mix(albedo,turf,apron);
   }
   float dz=wp.z-10.18;
   float right=wp.x-6.6-.27*dz-1.46*(1.-cos(dz*.25));
   float left=wp.x+11.91+1.67*dz/(1.+.066*max(-4.,dz));
   float farEdge=max(.69-abs(right),.856-abs(left)*.545);
   float weight=apron*(1.-smoothstep(9.24,11.8,wp.z));
   float edge=mix(mix(-.26,clamp(farEdge,-.26,.26),smoothstep(7.8,9.1,wp.z)),color.w-1.,weight);
   float shoulder=noise(uv*2.87)*.048+noise(uv*12.21)*.054+noise(uv*38.)*.036-.069;
   float feather=.036+min(.084,.48*fwidth(edge));
   clay=smoothstep(-feather,feather,edge+shoulder)*(1.-smoothstep(10.,27.,dz));
   float tone=.916+.123*noise(uv*2.2)+.128*noise(uv*15.7)+.096*noise(uv*75.);
   vec3 loam=vec3(.69,.51,.404)*tone;
   loam*=.84+.16*smoothstep(-.03,.174,edge+shoulder);
   float verge=1.-smoothstep(.011,.158,abs(edge+shoulder));
   loam*=mix(vec3(1.),vec3(.857,.902,.69),verge*.64);
   albedo=mix(albedo,loam,clay);
   albedo*=1.-verge*(.037+.081*wxLand.y);
   if(apron>.0)contact=contactAt(wp)*apron;
   parkFilm=clay;
   if(night>.0&&apron>.0)for(int i=0;i<3;i++){
    vec3 pos=i==0?vec3(-6.59,.34,-2.02):i==1?vec3(-3.45,.34,-1.45):vec3(-.87,.92,-.48);
    vec3 l=pos-wp;
    emit+=night*apron*albedo*vec3(1.,.73,.355)*(.33+.35*abs(dot(n,normalize(l))))/(1.+dot(l,l)*1.25);
   }
 }
 float hills=smoothstep(2250.,6300.,dist);
 // Retain cool crest silhouettes between successive warm valley layers.
 float ridge=smoothstep(6.,263.,wp.y);
 vec3 distant=mix(vec3(.185,.325,.349),vec3(.159,.279,.346),ridge);
 distant+=vec3(.087,.038,.012)*tw*max(0.,dot(n,sun));
 albedo=mix(albedo,distant*(.88+.21*forest),hills);
 float farBand=smoothstep(870.,2310.,dist)*(1.-smoothstep(2900.,6900.,dist));
 albedo=mix(albedo,albedo*vec3(.927,.967,1.022),farBand*ridge);
 #else
 albedo*=.74+.33*noise(wp.xz*1.76)+.25*noise(wp.xy*2.2);
 albedo=mix(albedo,vec3(.20,.36,.23),.17);
 n=normalize(n+vec3(0,.84,0));light=.55*max(0.,dot(n,sun))+.23;
 #endif
 vec3 shade=mix(vec3(.686,.722,.774),vec3(.592,.508,.588),tw);
 vec3 key=mix(vec3(.687,.615,.487),vec3(1.144,.838,.45),tw);
 float diff=mix(sqrt(light),smoothstep(-.045,.45,light),.37);
 vec3 tint=shade*(.74+.245*max(n.y,0.))+key*occ*diff;
 #if CATEGORY==0
 if(int(color.w+.5)>=16&&int(color.w+.5)<30)tint+=dusk*vec3(.442,.305,.107)*occ;
 #elif CATEGORY==2
 tint+=dusk*vec3(.442,.305,.107)*occ*apron;
 #endif
 tint=mix(tint,vec3(.117,.167,.241)*(.75+.37*max(0.,n.y)+diff*.63),night);
 vec3 col=albedo*tint+emit;
 #if CATEGORY==0
 if(k>=30){
   if(k!=30&&wxLand.z>.05&&wxNoise(wp.xz*1.9+wp.y*1.5)<wxLand.z*.65&&color.g>.145)discard;
   col=wxLeaf(col,wp,n.y,night,0.,k==30?1.:.07);
 }else{
   if(k>=16&&k!=18)col=grassLight(wxGrass(col),occ,smoothstep(.001,.052,wp.y));
   else if(k<16)col=fixtureLight(col,k,wp,n,d,occ);
   col=walkGround(col,wp,n,night,dusk);
   if(k<16)col=snowLip(col,k,wp,n);
 }
 #elif CATEGORY==1
 col=walkGround(col,wp,n,night,dusk);
 #elif CATEGORY==2
 if(water<.1){
  vec3 turf=wxGrass(col);
  if(apron>.001){
    turf=mix(turf,grassLight(turf,occ,.0),apron);
    vec3 claySky=vec3(.072,.106,.147)*(1.-night)*(.44+.56*tw);
    col+=claySky*clay*apron*(1.-.22*occ);
  }
  col=mix(turf,col,max(road,clay));
  col=walkGround(col,wp,n,night,dusk);
 }
 #else
 if(dist<95.&&wxLand.z>.05&&wxNoise(wp.zx*1.17+wp.y*.77)<wxLand.z*.57&&color.g>.226)discard;
 col=wxLeaf(col,wp,n.y,night,0.,.23);
 #endif
 #if CATEGORY==0 || CATEGORY==2
 // Snow can blow sideways under a low seat or plaque. Its projected
 // overhang confines this frost to the foot of the imported fixtures.
 if(wxLand.x>.054&&contact.y>.008&&walkCover<.997){
   float edgeSnow=smoothstep(.013,.246,contact.y)*smoothstep(.054,.423,wxLand.x);
   vec3 under=mix(vec3(.658,.749,.872),vec3(.219,.267,.361),night);
   under*=.923+.131*noise(wp.xz*9.3);
   col=mix(col,under,(1.-walkCover)*edgeSnow*(.84-.18*contact.x));
 }
 if(night>.5&&wxLand.x>.054&&wp.y<.12&&dist<26.){
   float lantern=smoothstep(.037,.287,emit.r)*smoothstep(.054,.397,wxLand.x);
   col+=vec3(.119,.056,.017)*lantern*(1.-smoothstep(15.,26.,dist));
 }
 // A cool contact, independent of direct sun and retained under the snow.
 float sealed=dot(contact,vec2(.415,.152));
 col*=1.-sealed*vec3(1.,.924,.798)*(1.-.24*wxLand.x);
 #endif
 col=wxAerial(atmospheric(col,d,dist),wp,night,dusk,mix(.77,.041,smoothstep(15.,370.,dist)));
 // Avoid a ruler-straight break where the DEM and the sky meet. Use
 // exactly the same sky radiance as the adjacent pixel (weather included).
 if(dist>1700.&&abs(d.y)<.057){
   float veil=clamp(wxAir.y+wxAir.z+.83*wxAir.w,0.,1.);
   float merge=smoothstep(3210.-1450.*veil,8620.-3510.*veil,dist);
   merge*=1.-smoothstep(.007,.049,abs(d.y));
   if(merge>.001)col=mix(col,sky(d),merge);
 }
 #if CATEGORY==0
 o=vec4(col,trackedAlpha(1.,wp));
 #else
 o=vec4(col,1.);
 #endif
}
`;

const mix=(a,b,t)=>a+(b-a)*t;
const clamp=(a,b,c)=>Math.min(c,Math.max(b,a));
// Traversal renders exactly one walk per frame. This attachment is
// overwritten in full on every draw, unlike a location's cached shadows.
let walkSurface,surfaceUsers=0;
export function acquireSurface(un,Vn,xs,$i,pe){
 walkSurface??=new un(2,2,{type:Vn,depthTexture:new xs(2,2,$i),minFilter:pe,magFilter:pe});
 surfaceUsers++;
 return walkSurface;
}
export function releaseSurface(){
 if(!--surfaceUsers){walkSurface.dispose();walkSurface=null;}
}
export function parkPaintOptions(i,No,Ze){
 const defines=i===0?{CATEGORY:i,TRACK_MOTION:1,UTATSU_WIND:1}:{CATEGORY:i};
 return {glslVersion:No,side:Ze,defines,vertexShader:vertex,fragmentShader:fragment};
}
export function createPark({fastDraw=false,campusPrecipitation,Ar,se,X,Nt,$n,Uo,Ft:Mesh,bn,un,hn,qt:Geometry,Jt:Attribute,zi,De,xs,$i,pe,Vn,No,Ze,Ve,Pi,oe,en,Bn,lightPresets,palettes,lenses}){
 const scene=new $n(),disposed=new Set();
 scene.name="Kanazawa / Utatsuyama";
 // Light pools on the seats and sign are shaded locally, with no campus lamps.
 scene.userData.localLighting=true;
 // Only depth is sampled. Both passes can use a single-channel colour buffer.
 const canopy=new un(1536,1536,{format:1028,depthTexture:new xs(1536,1536,$i)});
 const shadow=new un(3072,3072,{format:1028,depthTexture:new xs(3072,3072,$i)});
 const surface=acquireSurface(un,Vn,xs,$i,pe);
 const sun=new X(),lightCam=new zi(-18,18,14,-14,.1,95),lightMatrix=new Nt();
 const shared={...climate.uniforms,sun:se(sun),dusk:se(1),night:se(0),dawn:se(0),clock:se(0),atlas:se(null),parkShade:se(null),parkLife:se(1),canopy:se(canopy.depthTexture),relief:se(shadow.depthTexture),lightMatrix:se(lightMatrix)};
 // The three warm marker lamps at the benches and panorama plaque also
 // illuminate nearby receivers in the native ray pass.
 scene.userData.lightRig=makeLightRig([
  [-6.59,.34,-2.02,3.3,1.,.492,.104,.69],[-3.45,.34,-1.45,3.3,1.,.492,.104,.69],
  [-.87,.92,-.48,3.8,1.,.492,.104,.84]
 ]);
 scene.userData.lightingUniforms=shared;
 shared.motionFrame=se(new Float32Array(4));
 shared.motionWind=se(new Float32Array(4));
 shared.motionClip=se(new Nt());
 attachWeather(scene,shared);
 const depth=new De({glslVersion:No,side:Ze,vertexShader:'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'out vec4 o;void main(){o=vec4(1.);}'});
 const paint=[0,1,2,3].map(i=>{
  const m=new De({...parkPaintOptions(i,No,Ze),uniforms:shared});
  m.defaultAttributeValues.parkTone=[0,0,0,0];m.defaultAttributeValues.normal=[0,1,0];m.userData.depth=depth;
  return m;
 });
 const rays=se(new Nt()),eye=se(new Nt());
 const skyMat=Ar(common+`
  uniform mat4 rays,eye;
  uniform float parkLife;
  // A distant group of kites against the western sky. Angular coordinates
  // keep the glide fixed to the basin through camera pans and lens changes.
  vec3 kites(vec3 col,vec3 d){
   if(parkLife<.5||night>.5||d.z>-.41||d.y<.027||d.y>.284||wxAir.x>.78)return col;
   float t=mod(wxLand.w+29.,119.);
   vec2 centre=vec2(-2.24+.063*t,.143+.019*sin(t*.22));
   vec2 q=d.xy/(-d.z)-centre;
   if(abs(q.x)>.175||abs(q.y)>.099)return col;
   float mask=0.;
   for(int i=0;i<3;i++){
    float f=float(i),s=1.-.174*f;
    vec2 p=q-(i==0?vec2(.0):i==1?vec2(-.072,.033):vec2(-.128,-.021));
    p.y-=.009*sin(.61*t+f*1.84);
    p/=s;
    if(abs(p.x)>.014||abs(p.y)>.014)continue;
    float bank=.225*sin(t*1.25+f*3.2);
    float flap=sin(t*9.3+f*4.)*smoothstep(.52,.91,cos(t*.84+f*.72));
    float x=abs(p.x);
    float wing=p.y-bank*p.x-x*(.54+flap*.71-41.*x);
    float feather=1.-smoothstep(.007,.011,x);
    float width=.00069*feather;
    mask=max(mask,(1.-smoothstep(width,width+.00089,abs(wing)))*feather*s);
   }
   return mix(col,vec3(.168,.215,.296),mask*(.72-.53*wxAir.x));
  }
  void main(){
   vec3 d=normalize(mat3(eye)*(rays*vec4(2.*st-1.,1.,1.)).xyz);
   vec3 c=sky(d);
   float west=dusk*(1.-wxAir.x)*smoothstep(.057,.47,d.y);
   c=mix(c,c*vec3(.87,1.046,1.069),.64*west);
   o=vec4(kites(c,d),1.);
  }
 `,{...shared,rays,eye});
 const skyMesh=new Mesh(new bn(2,2),skyMat);skyMesh.renderOrder=-1000;skyMesh.frustumCulled=false;skyMesh.userData.noShadow=true;scene.add(skyMesh);
 const post=new $n(),quad=new Uo();
 const solar=se(new X()),lens=se(new X()),veilTint=se(new X()),glow=se(new X());
 const finalMat=Ar(motionOutput+`
  uniform highp sampler2D beauty;
  uniform highp sampler2D viewDepth;
  uniform float dusk,night;
  uniform vec3 solar,lens,veilTint,glowInk;
  uniform vec4 wxAir;
  float openSky(vec2 uv){
    return smoothstep(.9956,.9989,textureLod(viewDepth,uv,0.).x);
  }
  // Campus solar shafts in the local display-space pass. A disc-shaped
  // depth test also gates the veil as a bough passes across the solar disc.
  vec3 throughBranches(vec3 c,vec2 pixel){
    if(solar.z<=.0||night>.5||wxAir.x>.998)return c;
    vec2 delta=solar.xy-st;
    vec2 scale=vec2(pixel.y/pixel.x,1.);
    float d=length(delta*scale);
    float edge=1.-smoothstep(.92,1.,2.*max(abs(solar.x-.5),abs(solar.y-.5)));
    if(edge<.0001||d>.96)return c;
    vec2 r=vec2(.0044,0.);
    float seen=0.;
    for(int j=0;j<16;j++){
      r=mat2(-.737369,.67549,-.67549,-.737369)*r;
      seen+=openSky(solar.xy+r*sqrt(float(j)+.36)/scale);
    }
    seen*=.0625;
    seen*=edge*max(0.,1.-wxAir.x)*(1.-smoothstep(.61,.96,d));
    if(seen<.002)return c;
    float fade=exp(-d*3.3)*seen;
    float az=atan(abs(delta.x)*lens.z);
    float v=lens.x*exp(-pow(az/.66,1.35))*seen*mix(.54,1.42,smoothstep(.22,.95,st.y));
    c*=1.+v*veilTint*mix(.61,.516,dusk)*(1.-.8*smoothstep(.60,.961,c.r));
    c+=glowInk*(.069*fade+.035*seen*exp(-d*9.));
    if(lens.y>0.&&d<.82){
      vec3 lightSum=vec3(0.);
      float jitter=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
      for(int j=0;j<20;j++){
        float f=(float(j)+jitter)*.05;
        vec2 p=st+delta*(.32+.666*f);
        float w=1.-smoothstep(.034,.162,length((solar.xy-p)*scale));
        lightSum+=clamp(textureLod(beauty,p,0.).rgb-.785,0.,.93)*w;
      }
      c+=lightSum*(.075*lens.y*seen)*(1.-smoothstep(.04,.74,d))*veilTint;
    }
    return c;
  }
  void main(){
    vec2 pixel=1./vec2(textureSize(beauty,0));
    vec4 centre=texelFetch(beauty,ivec2(gl_FragCoord.xy),0);
    vec3 c=centre.rgb;
    vec3 glow=vec3(0.);
    vec3 soft=vec3(0.);
    for(int i=0;i<8;i++){
      float t=float(i)+.5;
      vec2 p=vec2(sin(t*2.4),cos(t*2.4))*pixel;
      glow+=max(vec3(0.),textureLod(beauty,st+p*(1.+t*1.49),0.).rgb-vec3(.84-.26*night));
      soft+=textureLod(beauty,st+p*.68,0.).rgb;
    }
    // Preserve the fine snow and grass strokes below the viewer.
    c=mix(c,soft*.125,.188+.078*dusk-.075*night)+glow*(.026+.016*night);
    c=throughBranches(c,pixel);
    c*=1.015-.122*dot(st-.5,st-.5);
    c=mix(c,vec3(1.)-.154*exp(-(c-.846)*5.8),smoothstep(.81,.97,c));
    o=vec4(c,presentAlpha(centre.a));
  }
  `,{beauty:se(surface.texture),motionFrame:shared.motionFrame,dusk:shared.dusk,night:shared.night,viewDepth:se(surface.depthTexture),
    solar,lens,veilTint,glowInk:glow,wxAir:shared.wxAir});
 const screen=new Mesh(new bn(2,2),finalMat);screen.frustumCulled=false;post.add(screen);
 let curb,ground,time="dusk",dirty=true,grove,loss=-1;
 const pose=[-.4,8.22,0,-.083,0];
   // Curb centreline sampled from the sill of the Blender railing at 12.5 cm.
  function edge(u){
    const a=Math.max(0,Math.min(curb.length-1,(u+10.5)*8));
    const i=Math.min(Math.floor(a),curb.length-2);
    return mix(curb[i],curb[i+1],a-i);
  }
  // The same coordinates are used for imported vertices, benches and walk bounds.
  const seats=[[-6.59,-2.02,.75,.215],[-3.45,-1.45,.69,.215]];
  function solid(u,v){
    const nearBox=(a,b,w,d)=>Math.hypot(Math.max(Math.abs(a)-w,0),Math.max(Math.abs(b)-d,0))<.175;
    if(seats.some(([x,z,w,d])=>nearBox(u-x,v-z,w,d)))return true;
    const x=u+.87,z=v+.48;
    return nearBox(x*.927+z*.375,z*.927-x*.375,.533,.26);
  }
  function lookout(scene,source,survey,fit){
    const patch=fit?.patch??joinSummit(source.meshes,survey,source.curb);
    const shade=new hn(fit?.shade??groundShade(source),512,256);
    shade.minFilter=shade.magFilter=pe;shade.needsUpdate=true;
    shared.parkShade.value=shade;
    ground=groundProbe(patch,fit?.index);
    pose[4]=ground(pose[0],pose[1]);
    scene.userData.sounds=lookoutSound(ground);
    const lawn=new Geometry();
    lawn.setAttribute("position",new Attribute(patch.position,3));
    lawn.setAttribute("parkTone",new Attribute(patch.parkTone,4));
    lawn.setIndex(new Attribute(patch.ix,1));
    if(fit)lawn.setAttribute("normal",new Attribute(fit.normal,3));
    else lawn.computeVertexNormals();
    if(fastDraw){
      // Keep the collision index and normal accumulation in source order.
      // Only the draw list is reordered, like the blades immediately above it.
      const {ix,runs}=fit?.draws[0]??grassRuns(patch.position,patch.ix);
      lawn.setIndex(new Attribute(ix,1));lawn.setDrawRange(0,ix.length);
      lawn.userData.runs=runs;
    }
    const terrace=new Mesh(lawn,paint[2]);
    terrace.name="Utatsu lawn and woodland trail";
    scene.add(terrace);
    for(const m of source.meshes){
      const {id,name,position,normal,parkTone}=m;
      if(id>=16&&id<=19)continue;
      const blade=id===20||id===21;
      const {ix,runs}=fastDraw&&blade?(fit?.draws[id]??grassRuns(position,m.ix)):m;
      const g=new Geometry();
      for(const [key,a,stride] of [['position',position,3],['normal',normal,3],['parkTone',parkTone,4]])
        g.setAttribute(key,new Attribute(a,stride));
      g.setIndex(new Attribute(ix,1));
      g.setDrawRange(0,ix.length);
      if(runs)g.userData.runs=runs;
      if(blade){
        g.computeBoundingSphere();
        g.boundingSphere.radius+=.10;
      }
      const mesh=new Mesh(g,paint[0]);
      mesh.name='utatsu-'+id+'-'+name;
      mesh.userData.always=true;
      if(blade)mesh.userData.noShadow=true;

      scene.add(mesh);
      if(id===30){
        // Blender only modelled the western boughs. Continue them about the actual trunk.
        const [px,pz]=[21.79,-9.03];
        for(const a of [2.16,-2.07]){
          const crown=mesh.clone(),c=Math.cos(a),s=Math.sin(a);
          crown.name=mesh.name+(a>0?'-east':'-north');
          crown.rotation.y=a;
          crown.position.set(px-c*px-s*pz,a>0?-.25:-.43,pz+s*px-c*pz);
          scene.add(crown);
        }
      }
    }
  }

 function floor(u,v){
   if(u< -9.93||u>4.69||v>10.77||solid(u,v))return null;
   const slope=(edge(u+.12)-edge(u-.12))/.24;
   return v>=edge(u)+.244*Math.hypot(1,slope)?ground(u,v):null;
 }
 const base=name=>new URL("assets/kanazawa/"+name,document.baseURI).href;
 const read=(name,kind="raw")=>readAsset(base(name),kind,name,false);
 // Compile the actual material objects while geometry is in flight. The
 // private proxies have no vertices, never enter the visit or its shadows,
 // and die as soon as the parallel compiler finishes linking.
 async function prewarm(){
  if(!Ve.compileAsync||!Ve.extensions?.has("KHR_parallel_shader_compile"))return;
  const g=new Geometry(),surfaceSet=new $n(),depthSet=new $n(),old=Ve.getRenderTarget();
  const programs=[];
  try{
   const colours=[...paint,...grove.materials,skyMat];
   const depths=new Set(colours.map(m=>m.userData.depth).filter(Boolean));
   for(const m of colours)surfaceSet.add(new Mesh(g,m));
   for(const m of depths)depthSet.add(new Mesh(g,m));
   try{
    Ve.setRenderTarget(surface);programs.push(Ve.compileAsync(surfaceSet,oe,scene));
    Ve.setRenderTarget(shadow);programs.push(Ve.compileAsync(depthSet,lightCam,scene));
    Ve.setRenderTarget(null);programs.push(Ve.compileAsync(post,quad));
   }finally{Ve.setRenderTarget(old);}
  }finally{
   await Promise.allSettled(programs);
   g.dispose();
  }
 }
 const releaseMeshes=[];
 async function load(){
  let source,survey,bytes;
  const {makeGrove}=await import("./grove.js");
  grove=makeGrove({scene,shared,common:summit,Mesh,Geometry,Attribute,De,No,Ze,en,Bn,se,X,lightPresets,palettes});
  const ready=Promise.all([grove.load(read),
   read("utatsu-fit.bin").then(data=>{bytes=data;},()=>{}),
   ...["lookout.bin","district.bin","terrain.bin","land.bin"].map(async name=>{
    if(name==="district.bin"||name==="terrain.bin"){
     const data=await readAsset(base(name),name==="terrain.bin"?"utatsu":"region",name,fastDraw);
     if(data.summit)survey=data.summit;
     const release=installMeshes(data,Geometry,Attribute,(g,type)=>{
      const mesh=new Mesh(g,paint[type]);
      mesh.name=["","Kanazawa buildings","Ishikawa terrain","Woodland"][type];
      mesh.userData.noShadow=type===3||g.boundingBox.distanceToPoint(new X())>650;
      scene.add(mesh);
     });
     releaseMeshes.push(release);
     return;
    }
    if(name==="lookout.bin"){
     source=await readAsset(base(name),"lookout",name,false);return;
    }
    const buffer=await read(name);
    if(buffer.byteLength!==4096*4096*4)throw Error("Missing land cover");
    const map=new hn(new Uint8Array(buffer),4096,4096);
    map.minFilter=map.magFilter=pe;map.needsUpdate=true;
    shared.atlas.value=map;
  })]);
  const preparing=prewarm().catch(()=>{}); // Optional. Render can still compile lazily.
  try{
   await ready;
   const fit=openFit(bytes,source,survey,grove.herbs,fastDraw);
   scene.userData.utatsuFit=!!fit;
   curb=source.curb;lookout(scene,source,survey,fit);
   grove.replant(scene.children.filter(m=>m.material===paint[3]).map(m=>m.geometry),ground,fit?.seats);
   changeTime("dusk");
  }finally{await preparing;}
 }
 function changeTime(name){
  time=name;const vector={morning:[-.52,.235,.828],day:[-.635,.693,-.36],dusk:[.424,.084,-.901],night:[.31,.39,-.865]}[name];
  sun.set(...vector).normalize();grove.changeTime(name);
  const style=lenses[name],walk=style.walk??style;
  lens.value.set(walk.veil,walk.shaft,1);
  veilTint.value.set(...style.tint);glow.value.copy(lightPresets[name].glow);
  shared.dawn.value=+(name==="morning");shared.night.value=+(name==="night");shared.dusk.value=+(name==="dusk");
  dirty=true;
 }
 let leafStamp=-1;
 function cast(plants){
   lightCam.position.copy(sun).multiplyScalar(46);lightCam.lookAt(0,0,0);lightCam.updateMatrixWorld();
   lightMatrix.multiplyMatrices(lightCam.projectionMatrix,lightCam.matrixWorldInverse);
   // Foliage must project its cutout, not its supporting triangles.
   const saved=[];
   try{
    for(const m of scene.children){
     if(!m.visible)continue;
     saved.push([m,m.material]);
     if(plants?!m.userData.plantShadow:m.userData.noShadow)m.visible=false;
     else m.material=m.material.userData.depth??depth;
    }
    Ve.setRenderTarget(plants?canopy:shadow);Ve.clear();Ve.render(scene,lightCam);
   }finally{
    for(const [m,original] of saved){m.material=original;m.visible=true;}
   }
 }
 function render(native){
  const prev=Ve.getRenderTarget(),auto=Ve.autoClear;
  try{
   Ve.autoClear=false;
   const level=Math.round(shared.wxLand.value[2]*16);
   const t=shared.wxLand.value[3];
   if(dirty)cast(false);
   if(dirty||level!==loss||(time!=="night"&&Math.abs(t-leafStamp)>.099)){
     cast(true);leafStamp=t;loss=level;
   }
   dirty=false;
   const w=Pi.width,h=Pi.height;
   surface.setSize(w,h);oe.updateMatrixWorld(true);
   rays.value.copy(oe.projectionMatrixInverse);eye.value.copy(oe.matrixWorld);
   const v=solar.value.copy(sun).transformDirection(oe.matrixWorldInverse);
   const p=oe.projectionMatrix.elements;
   lens.value.z=2/p[0];
   if(v.z<-.001)v.set(.5-.5*v.x*p[0]/v.z,.5-.5*v.y*p[5]/v.z,1.);
   else v.z=0.;
   shared.clock.value=performance.now()*.0001;
   shared.parkLife.value=+(globalThis.__hasuLife!==false);
   native?.motion?.(scene,shared,null,false);
   Ve.setRenderTarget(surface);Ve.clear();campusPrecipitation(Ve,scene,oe,"park");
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
 let freed=false;
 function dispose(){
  if(freed)return;
  freed=true;
  for(const root of [scene,post])for(const m of root.children){
   if(!disposed.has(m.geometry)){disposed.add(m.geometry);m.geometry.dispose();}
  }
  for(const mat of [...paint,skyMat,finalMat,depth])mat.dispose();
  grove?.dispose();
  canopy.dispose();shadow.dispose();releaseSurface();shared.atlas.value?.dispose();shared.parkShade.value?.dispose();
  for(const release of releaseMeshes)release();
  shared.atlas.value?.image?.data?.buffer?.transfer?.(0);
 }
 return {load,render,withSun,floor,dispose,scene,pose,changeTime,get time(){return time}};
}
