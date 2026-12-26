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
void main(){
 vec3 p=position;float time=wxLand.w;int k=int(ink.a*255.+.5);
 float phase=dot(p.xz,vec2(.291,.246));
 #ifdef FLORA
   float breeze=detail.x*mix(.85,1.38,smoothstep(2.,8.,p.y));
   float wave=sin(time*1.2-phase)*.083+sin(2.08*time+phase*2.13+p.y)*.052;
   p.xz+=wxWind.xy*breeze*(.073+wave);
   p.y+=.018*wxWind.z*breeze*sin(time*2.07+phase*2.+p.y);
 #elif defined(WOODLAND)
   p.xz+=wxWind.xy*detail.x*(.033+.039*sin(time*1.2-phase))*((k==74||k==32)?3.48:1.0);
 #elif defined(CLOTH_MESH)
   float wave=sin(time*1.76+phase+uv.x*1.6)+.43*cos(time*2.71+p.y*5.+phase-uv.x*3.);
   p.xz+=wxWind.xy*detail.x*(.055+.059*wave);
   p.y+=detail.x*detail.x*(.014+.013*wave)*wxWind.z;
 #endif
 if(k==65){
   p.z+=uv.y*(.041*cos(time*1.465+detail.x*42.+uv.y*4.)+.038*sin(time*1.8+p.x*3.2+uv.y*6.));
   p.x+=uv.y*.049*sin(time*1.22+detail.x*16.+uv.y*2.71);
 }
 if(k==55){p.y+=.081*detail.x*sin(p.x*11.+time*6.3+p.y*5.73);p.x+=.027*detail.x*cos(time*5.3+16.*p.y+p.z*12.);}
 al=ink;wp=p;nrm=normal;stMap=uv;f=detail;
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
}`;
const shared=`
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
#ifdef WOODLAND
 if(int(al.w*255.+.5)==74&&wxLand.z>(.26+.55*al.g+.31*al.r))discard;
#endif
#ifdef FLORA
 cutout(int(al.w*255.+.5));
#endif
 o=vec4(1.);
}`;
const lighting=`
uniform mat4 lightMatrix,waterVP;
uniform sampler2D relief,reflector,bark,lettering,jets;
uniform vec4 lampPos[20],lampInk[20];
uniform float reflectPass,waterY,shadowSize,localMist,sceneMode;
uniform vec3 waterTint;
out vec4 o;
float vis(vec3 p,vec3 n){
 vec3 st=(lightMatrix*vec4(p+n*(.008+.009*(1.-abs(dot(n,sun)))),1.)).xyz*.5+.5;
 float edge=max(abs(st.x-.5),abs(st.y-.5));
 if(edge>.4997||st.z>.999||st.z<.001)return 1.;
 float bias=(.011+.021*(1.-max(.0,dot(n,sun))))/shadowSize;
 float v=0.;vec2 d=vec2(.817,.579);
 float width=mix(.000115,.000213,smoothstep(6.,60.,length(wp-cameraPosition)));
 for(int j=0;j<10;j++){
  d=mat2(-.737369,.67549,-.67549,-.737369)*d;
  v+=step(st.z-bias,textureLod(relief,st.xy+d*sqrt(float(j)+.6)*width,0.).r);
 }
 return mix(v*.1,1.,smoothstep(.437,.5,edge));
}
bool interior(vec3 p){return sceneMode==4.&&p.y<2.74&&((abs(p.x+29.945)<2.49&&p.z>30.4&&p.z<40.84)||(abs(p.x-.83)<3.73&&p.z>58.74&&p.z<74.8));}
vec3 lanterns(vec3 p,vec3 n){
 bool inside=interior(p);
 if(!inside&&sceneMode!=5.&&night+dusk<.001)return vec3(0.);
 vec3 sum=vec3(0.);
 for(int j=0;j<20;j++){
  vec3 v=lampPos[j].xyz-p;
  float d=dot(v,v)*lampPos[j].w;
  if(d<1.)sum+=lampInk[j].rgb*(1.-d)*(1.-d)*(.27+.73*max(dot(n,normalize(v)),0.))/(1.+d*5.);
 }
 return sum*(inside?.763+.311*night:sceneMode==5.?(.616+.256*night):night+.31*dusk);
}
vec3 fogAt(vec3 c,vec3 d,float range){
 float s=max(dot(sun,d),0.);
 vec3 h=mix(mix(vec3(.668,.811,.887),vec3(.914,.704,.576),dusk),vec3(.078,.114,.202),night);
 float w=1.-exp(-range*localMist*(.9+.23*dawn+.34*dusk));
 c=mix(c,h,w);
 c+=pow(s,11.)*(1.-exp(-range*.016))*vec3(.246,.167,.092)*(dusk+.48*dawn);
 return wxAerial(c,wp,night,dusk,.69);
}
float wood(vec2 t){
 float w=noise(vec2(t.x*1.17,t.y*5.9));
 t.y+=.018*noise(t*vec2(.81,5.1))+.0035*sin(t.x*10.+t.y*5.);
 float k=.54*noise(t*vec2(2.7,69.))+.25*noise(t*vec2(7.,213.))+.21*w;
 vec2 dd=fwidth(t);
 float grain=sin(t.y*92.+14.*w+1.1*sin(t.x*2.));
 return .804+.386*k+.021*grain*(1.-smoothstep(.001,.037,dd.y));
}
float granite(vec3 p){
 vec2 uv=p.xz+vec2(.61,.845)*p.y;
 float v=.5*noise(uv*5.1)+.28*noise(uv*18.)+.22*noise(uv*60.);
 float crystal=noise((uv+noise(uv*11.)*.018)*171.);
 return .76+.42*v+.092*(crystal-.4)+.116*smoothstep(.73,.9,crystal);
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
export const surfaceFragment=common+shared.replace('uniform vec4 wxLand,wxSeason,wxAir;','')+lighting+`
void main(){
 if(reflectPass>.5&&wp.y<waterY+.007)discard;
 vec3 delta=wp-cameraPosition;float dist=max(.02,length(delta));vec3 d=delta/dist;
 vec3 n=normalize(nrm);
 if(dot(nrm,nrm)<.001)n=normalize(cross(dFdx(wp),dFdy(wp)));
 if(dot(n,d)>.0)n=-n;
 int k=int(al.w*255.+.5);
 vec3 c=al.rgb,emit=vec3(0.);
 vec2 uv=wp.xz+vec2(.875,.663)*wp.y;
 float ao=.19+.81*f.y;
 float tw=dawn+dusk,shiny=.0;
 float alpha=1.;
 #ifdef WOODLAND
   if(k==74&&wxLand.z>.001&&wxLand.z>(.26+.55*al.g+.31*al.r))discard;
 #endif
 #ifdef PRINT
   float coverage=texture(lettering,stMap).a;
   if(coverage<.39)discard;
   if(k==37)emit=c*night*.97;
 #endif
 #ifdef FLORA
   vec4 pigment=cutout(k);
   n=normalize(nrm+vec3(.0,.23,.0));
   float sunlit=dot(n,sun);
   float light=vis(wp+vec3(0.,.032,0.),n);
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
   if(k==20)base*=mix(.57,.88,1.-fract(stMap.y));
   if(k==51)base=c*(.93+.24*q);
   base*=mix(vec3(.987,1.,.982),vec3(1.22,.869,.637),tw);
   base*=mix(vec3(1.),vec3(.168,.221,.354),night);
   base+=c*lanterns(wp,n)*1.19;
   float ever=(k==17||k==43||k==21||k==20||k==51)?1.:.0;
   vec3 uncovered=base;
   if(k==19&&wxSeason.z>.0){
    float hot=.5+.48*noise(wp.xz*.71+wp.y*.76);
    base=mix(base,mix(vec3(.628,.088,.046),vec3(1.,.555,.065),hot)*(.48+.713*q)*(1.-night*.69),wxSeason.z*.93);
   }else if(k!=51)base=wxLeaf(base,wp,n.y,night,float(k==18),ever);
   if(ever>.5&&wxLand.x>.008&&k!=51){
    // Keep the dark undersides of needle sprays and low clipped shrubs.
    // The visible tips collect the densest cap on the top, between bundles.
    vec3 shaded=uncovered*mix(vec3(1.),vec3(.53,.684,.789),wxSeason.w);
    float m=noise(wp.xz*1.012+vec2(.677,-1.003)*wp.y);
    float exposed=.43*n.y+.16*sunlit+.195*r+.283*m+.141*q+.107*light;
    exposed-=.382*smoothstep(.04,.485,d.y);
    float cap=smoothstep(.422,.842,exposed);
    cap=mix(.119,.972,cap);
    if(k==20)cap*=.58+.371*smoothstep(.04,.35,wp.y);
    base=mix(base,mix(shaded,base*(.881+.174*q),cap),smoothstep(.021,.221,wxLand.x));
   }
   base*=1.-wxLand.x*.058;
   o=vec4(fogAt(base,d,dist),1.);return;
 #elif defined(WATER_SURFACE)
   float t=wxLand.w;vec2 p=wp.xz;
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
   float eta=pow(1.-abs(dot(n,d)),2.);
   float shallow=smoothstep(.112,.94,-d.y);
   vec3 dye=mix(waterTint,waterTint+vec3(.157,.163,.108),shallow);
   dye+=vec3(.019,.037,.033)*noise(p*1.6+.173*w);
   dye=mix(dye,dye*vec3(.74,.94,1.21),wxSeason.w);
   dye*=mix(vec3(1.),vec3(.17,.226,.324),night);
   float fres=mix(.31+.53*eta,.49+.43*eta,night);
   c=mix(dye,mirror*vec3(.915,1.,1.018),min(fres,.924));
   float glitter=pow(max(0.,dot(reflect(d,n),sun)),120.);
   c+=vec3(1.,.839,.655)*glitter*.308*vis(wp,vec3(0.,1.,0.))*(1.-night*.57);
   c+=lanterns(wp,vec3(0.,1.,0.))*.148;
   if(sceneMode==1.){
    float shade=(1.-smoothstep(2.06,2.686,abs(wp.x)))*(1.-smoothstep(.48,1.52,abs(wp.z-.15)));
    c=mix(c,c*vec3(.91,.88,.78)+.02*dye,shade);
   }
   c*=.964+.037*w;
   o=vec4(fogAt(c,d,dist),1.);return;
 #else
 float ndv=min(1.,abs(dot(-d,n)));
 vec3 r=reflect(d,n);
 vec3 env=mix(horizon(r)*.41,vec3(.226,.57,.84),max(0.,r.y));
 env=mix(env,vec3(.044,.086,.149),night);
 env=mix(env,vec3(.12,.192,.164),1.-smoothstep(-.21,.03,r.y+.124*noise(r.xz*8.)));
 float rim=pow(1.-ndv,3.);
 if(k==1||k==13||k==58||k==59){
  c*=wood(stMap);shiny=k==58?.158:.048;
  float grain=noise(stMap*vec2(2.1,107.)+vec2(0.,noise(stMap*vec2(2.,8.))*1.181));
  float wear=noise(uv*vec2(12.,7.47))*.49+noise(uv*39.)*.36+.15*grain;
  float damp=1.-smoothstep(.07,.71,wp.y+.126*noise(uv*3.86));
  if(k==58||k==59){
   vec3 age=k==59?vec3(.594,.533,.462):vec3(.65,.407,.313);
   c=mix(c,age,smoothstep(.41,.861,wear)*(k==59?.349:.18));
   c*=1.-.241*damp;
   c*=.941+.115*grain;
  }
  float ridge=grain-.5;
  n=normalize(n+.043*ridge*vec3(.31,.551,.77));
 }else if(k==60){
  c*=.924+.072*noise(uv*16.)+.064*noise(uv*135.);
  float watermarks=noise(vec2((wp.x+wp.z)*9.6,wp.y*1.43));
  c-=smoothstep(.52,.854,watermarks)*.056;
 }else if(k==61){
  float a=noise(uv*264.)*.392+noise(uv*104.)*.383+noise(uv*21.7)*.225;
  float grit=noise(uv*347.1);
  float lichen=noise(uv*vec2(5.1,2.36))*.539+noise(uv*31.)*.441;
  c*=.712+.486*a+.143*grit;
  c*=1.-.121*step(.79,grit)+.137*step(.9,a);
  c+=vec3(-.034,.013,-.087)*smoothstep(.62,.849,lichen);
  shiny=.03;
 }else if(k==62){
  c*=.9+.091*noise(uv*123.)+.073*noise(uv*vec2(15.,127.));
 }else if(k==12||k==32){
  float lines=texture(bark,vec2(stMap.x*.74,stMap.y*.54)).r;
  c*=.64+.52*lines+.244*noise(uv*8.7);
  c=mix(c,c*vec3(.684,1.21,.66),smoothstep(.59,.85,noise(uv*1.44))*.55);
 }else if(k==2||k==39||k==24||k==3||k==27||k==41||k==42){
  float m=granite(wp);
  c*=m;
  float lichen=smoothstep(.44,.69,noise(uv*2.47)*.6+noise(uv*11.23)*.4);
  if(k==2||k==39){
   float moss=clamp(f.x+.26*n.y+.145-.31*abs(n.y-.45),0.,1.);
   c=mix(c,vec3(.328,.404,.149)*(.66+.51*m),lichen*moss);
   if(sceneMode<1.5)c*=.63+.37*smoothstep(.01,.43,wp.y);
   float grain=noise(uv*321.);
   c*=.825+.27*grain+.059*step(.84,grain);
   c+=vec3(.132,.145,.13)*smoothstep(.81,.88,noise(uv*24.));
   float pores=smoothstep(.676,.796,noise(uv*65.)*.8+noise(wp.xz*31.)*.2);
   c*=1.-.22*pores;
  }
  if(k==24||k==42)shiny=.104;
 }else if(k==4||k==5){
  float patches=noise(uv*.87)*.465+noise(uv*3.6)*.316+noise(uv*14.8)*.219;
  float grit=noise(uv*123.)*.72+noise(uv*43.8)*.28;
  if(k==5&&sceneMode<1.5){
   float accents=noise(uv*3.546+.716*noise(uv*.374))*.65+.35*noise(uv*44.);
   c=mix(c,vec3(.332,.445,.216)*(1.06+.16*grit),smoothstep(.35,.68,accents));
   c*=.87+.174*noise(uv*24.312);
  }
  c*=.776+.206*patches+.226*grit;
  if(k==4)c*=1.+.152*smoothstep(.71,.82,grit)-.24*(1.-smoothstep(.16,.28,grit));
  else{c*=.572+.983*patches;c=wxGrass(c);}
 }else if(k==6||k==7||k==22||k==31||k==35){
  c*=.917+.096*noise(uv*36.);shiny=k==22?.41:.31;
  if(k==6||k==31)c+=c*vec3(.246,.225,.174)*rim;
 }else if(k==52||k==53){
  vec2 fuv=fract(stMap);float h=groupHash(floor(stMap)+vec2(f.x,17.));
  float wide=step(.51,f.x);
  vec2 edge=abs(fuv-vec2(.5,.51));
  if(edge.x<.32+.126*wide&&edge.y<.246+.072*wide){
   c=mix(vec3(.174,.224,.274),env,.61-.21*h)+vec3(.054,.041,.029)*h;
   c*=.917+.16*fuv.y;shiny=.196;
   float light=smoothstep(.617,.621,h);
   emit+=light*vec3(.964,.777,.502)*(.686+.221*h)*(night+.31*dusk);
   if(k==53){c*=vec3(.713,.644,.618);c*=.716+.303*smoothstep(.0,.134,fract(fuv.x*14.));}
   else if(edge.x<.014||edge.y<.016){c*=.43;emit*=.22;}
  }else{
   c*=.87+.124*smoothstep(.016,.072,edge.y);
   if(k==53)c*=.7+.33*smoothstep(.002,.03,fract(stMap.x*7.));
  }
 }else if(k==54){
  vec2 stone=wp.xz*vec2(1.96,2.065);
  vec2 off=abs(fract(stone)-.5);
  float joint=smoothstep(.475,.499,max(off.x,off.y));
  c*=.786+.173*groupHash(floor(stone))+.136*granite(wp);
  c*=1.-joint*.236;shiny=.119;
 }else if(k==55){
  float sparkle=.5+.5*sin(wp.y*52.+wxLand.w*11.+wp.x*13.);
  c*=.751+.431*sparkle;
  emit+=mix(vec3(.257,.313,.371),vec3(1.,.75,.414),night)*(.471+.418*sparkle);shiny=.59;
 }else if(k==56){
  vec2 uv=stMap*vec2(140.,26.);
  float coverage=textureLod(jets,(floor(uv)+.5)/vec2(140.,26.),0.).a;
  float r=length(fract(uv)-.5);
  float dotMask=(1.-smoothstep(.205,.48,r))*smoothstep(.15,.66,coverage);
  float jet=dotMask*(.783+.217*noise(vec2(wp.x*8.1,wp.y*16.56+wxLand.w*5.)));
  emit+=jet*vec3(1.12,1.232,1.306);
  c+=vec3(.106)*(.346+.318*sin(stMap.y*126.));
 }else if(k==57){
  float foamy=windWaves(uv*3.946,wxLand.w);
  c=mix(c,env,.39)+.116*foamy;shiny=.36;
 }else if(k==8||k==38||k==49){
  float sheen=smoothstep(.22,.8,noise(wp.xz*.176+wp.y*.36));
  c=mix(c,env,.26+.32*rim+.16*sheen);
  shiny=.42;
  c*=.91+.09*sheen;
  if(k==38){alpha=.163+.31*rim;emit+=env*.296;}
  if(k==8&&f.x>.03){
    float shining=(sceneMode==3.||sceneMode==4.)?mix(.58,1.235,smoothstep(.15,.51,f.x)):1.;
    emit+=vec3(1.,.693,.371)*f.x*shining*(night+.23*dusk);
   }
 }else if(k==9||k==10||k==45){
  float grain=.978+.059*noise(uv*83.);
  c*=grain;
  emit=c*(k==10?1.41:k==45?1.293:.859)*(night+.28*dusk+(k==10?.147:0.));
  if(k==10)c*=1.-.036*pow(.5+.5*cos(wp.y*221.),4.);
 }else if(k==11||k==33||k==25){
  c*=.929+.093*noise(uv*163.);
 }else if(k==74){
  c=wxLeaf(c,wp,n.y,night,0.,0.);
  n=normalize(n+vec3(.0,.51,.0));
 }else if(k==75||k==76){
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
 }else if(k==77){
  c*=.956+.091*noise(uv*138.);
 }else if(k==78){
  c*=.758+.254*granite(wp)+.054*noise(uv*34.);
  float fine=noise(uv*164.);
  c*=.914+.146*fine;
  shiny=.147;
 }else if(k==79||k==80||k==81){
  float p=noise(wp.xz*163.)*.57+noise(wp.xy*217.)*.43;
  c*=.913+.123*p+.043*noise(stMap*91.);
  shiny=k==80?.027:(k==79?.461:.214);
 }else if(k==63){
  c*=.935+.07*noise(uv*51.)+.038*sin(wp.x*64.);
 }else if(k==64){
  float stripe=smoothstep(.7,.99,sin(stMap.x*17.6+stMap.y*4.+noise(wp.yz*3.41)));
  alpha=.131+.183*rim+stripe*.087+.414*f.x;
  c=mix(c,env,.255);emit+=vec3(.348,.245,.198)*(.6+stripe);shiny=.43;
 }else if(k==65){
  float t=wxLand.w;vec2 a=stMap;
  float n=noise(a*vec2(4.42,3.74)+vec2(t*.09+f.x*11.75,-t*1.251));
  float thin=1.-smoothstep(.0,.5,abs(a.x-.5));
  float w=thin*(1.-smoothstep(.083,1.,a.y))*smoothstep(.0,.16,a.y);
  o=vec4(1.,.919,.803,.405*w*smoothstep(.28,.718,n));return;
 }else if(k==66){
  float t=wxLand.w;
  c*=.904+.178*noise(wp.xz*13.9+t*.328);
  n=normalize(n+vec3(.058*sin(wp.x*89.+t*3.),0.,.061*cos(wp.z*112.+t*6.66)));
  r=reflect(d,n);shiny=.31;
 }else if(k==67||k==73){
  float pt=noise(uv*vec2(2.,652.));
  c*=.93+.131*pt;
  c=mix(c,env,.091+.102*rim);
  shiny=k==67?.54:.17;
 }else if(k==68){
  vec2 g=stMap*vec2(37.,11.);
  g.x+=.5*mod(floor(g.y),2.);
  float arc=length(fract(g)-vec2(.5,.307));
  float edge=smoothstep(.316,.519,arc)*(1.-smoothstep(.526,.64,arc));
  c*=.847+.155*noise(uv*66.)+.126*edge;
  shiny=.47;
 }else if(k==69){
  vec2 stone=wp.xz*vec2(1.994,2.968);
  if(wp.x>3.17&&abs(wp.z)<3.22)stone=wp.xz*vec2(3.32,3.32);
  vec2 off=abs(fract(stone)-.5);
  vec2 wd=.67*fwidth(stone);
  float joint=max(smoothstep(.492-wd.x,.502+wd.x,off.x),smoothstep(.488-wd.y,.501+wd.y,off.y));
  c*=.673+.16*groupHash(floor(stone))+.213*granite(wp);
  c*=1.-joint*.242;shiny=.094;
 }else if(k==70){
  c*=.89+.192*noise(uv*46.);
  shiny=.523;
 }else if(k==72){
  emit+=c*1.31;
 }else if(k==26||k==44){shiny=.168;}
 else if(k==40){
  vec2 t=vec2(wp.x+wp.z,wp.y)*vec2(4.6,12.4);t.x+=.5*mod(floor(t.y),2.);
  float joint=min(min(fract(t.x),1.-fract(t.x)),min(fract(t.y),1.-fract(t.y))*.45);
  c*=.89+.17*hash(floor(t));c=mix(c,vec3(.65,.578,.494),.49*(1.-smoothstep(.006,.027,joint)));
 }else c*=.961+.082*noise(uv*18.4);
 float daylight=max(dot(n,sun),0.);
 float occ=vis(wp,n);
 float diff=mix(sqrt(daylight),smoothstep(-.015,.49,daylight),.419);
 vec3 bounce=mix(vec3(.699,.742,.854),vec3(.647,.568,.656),tw)*(.81+.188*n.y)*ao;
 vec3 key=mix(vec3(.557,.529,.426),vec3(.953,.699,.34),tw);
 vec3 tint=bounce+key*(occ*diff*(.752+.248*ao));
 tint=mix(tint,vec3(.154,.214,.333)*(.844+.131*n.y+.471*diff*occ)*ao,night);
 tint+=lanterns(wp,n);
 vec3 base=c*tint;
 if((sceneMode==3.||sceneMode==4.)&&wp.y<11.2){
   float under=1.-smoothstep(.11,.569,wp.y);
   vec3 fill=vec3(.154,.157,.144)*(.9+.12*n.y);
   base+=c*fill*(.815+.129*ao)*(1.-night*.546);
   if(wp.y>=-.2)base*=1.-.093*under*(1.-max(n.y,0.));
   if(k==9&&f.x>.15)emit*=.49+.292*f.x;
 }
 if(interior(wp)){
  base+=c*vec3(.243,.19,.129)*(.65+.35*ao)*(1.+night*.107);
  if(k==9)emit+=c*vec3(.12,.09,.07);
  if(sceneMode==4.&&wp.x< -26.){
   vec2 tea=wp.xz-vec2(-29.945,40.688);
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
 if(sceneMode==5.){
   float aisle=(1.-smoothstep(3.11,5.71,abs(wp.x)))*(1.-smoothstep(5.64,7.441,wp.y));
   float inside=smoothstep(2.375,4.261,abs(wp.x))*(1.-smoothstep(3.37,4.53,wp.y));
   float hall=clamp(inside+aisle,0.,1.)*smoothstep(-53.5,-50.,wp.z)*(1.-smoothstep(35.,36.75,wp.z));
   vec3 bake=mix(vec3(.324,.278,.204),vec3(.413,.341,.246),inside);
   bake*=1.+.134*n.y+.082*sin(wp.z*2.265)*cos(wp.x);
   bake+=night*vec3(.188,.174,.132);
   base+=hall*c*bake*(.41+.59*ao);
   if(k==10){emit+=vec3(.261,.157,.016)*(1.-night*.831);base*=vec3(1.01,.928,.833);}
   if(k==63){base=c*vec3(1.27,1.26,1.21)*(.92+.08*ao)*(1.-.58*night);}
   if(k==66||k==67||k==68||k==69||k==70||k==73){
    vec3 local=normalize(vec3(cos(wp.x*2.31)*.56,.913,sin(wp.z*2.08)*.71));
    float glint=pow(max(.0,dot(r,local)),k==69?28.:73.);
    float strip=sin(r.z*4.61+wp.z*2.2)*.36+sin(r.x*2.67+wp.x)*.62;
    float polish=k==69?.14:(k==68?.66:.531);
    float sheen=pow(max(.0,r.y),2.);
    base+=vec3(1.,.833,.684)*polish*(.57*glint+.348*sheen*max(.0,strip)+rim*.164);
    if(k==70)base+=vec3(.121,.221,.271)*(.573+(1.-ndv)*.43);
   }
 }
 float spec=pow(max(0.,dot(r,sun)),k==22?118.:47.);
 base+=shiny*(.24*env*(.157+.743*rim)+vec3(1.,.87,.724)*spec*occ*(1.-night*.645));
 if(k!=8&&k!=10&&k!=9&&k!=15&&k!=37&&k!=38&&k!=45&&k!=46&&k!=26&&k!=44&&k!=33&&k!=55&&k!=56&&k!=57){
   if(!interior(wp)&&(sceneMode!=5.||abs(wp.x)>17.9||wp.y>5.98||wp.z< -52.12||wp.z>36.28)&&(sceneMode!=2.||wp.y>9.||((wp.z>5.12||abs(wp.x)>12.1)&&wp.z>=-5.2&&abs(wp.x)<9.52)))base=wxGround(base,wp,n,night,dusk);
 }
 #ifdef PRINT
   if(k==15)base=mix(base,c*(.924-.32*night),.51);
 #endif
 o=vec4(fogAt(base+emit,d,dist),alpha);
 #endif
}`;
