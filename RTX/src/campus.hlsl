// Coordinates are Three.js world units. WebGL reads from the lower left.
// Reconstruct motion from the unjittered camera, with z still in device space.
cbuffer Params:register(b0){
 uint W,H,OW,OH;
 uint frame,reset,instanceMask,upscale;
 float4 eye;
 float4 sun;
 float4 mood; // dawn, dusk, night, indoor
 float4 jitter; // pixel jitter, delta milliseconds, original scene time in seconds
 column_major float4x4 invVP;
 column_major float4x4 VP;
 column_major float4x4 prevVP;
 float4 lights[16];
 float4 actor; // world-space foot position and eye height
 float4 actorPose; // cos/sin of previous yaw relative to now, height, sample count
 float4 lightColorRadius[16];
 float4 season; // spring, summer, autumn, winter
 float4 air;    // cloud cover, mist, rain, falling snow
 float4 land;   // snow cover, wetness, deciduous loss, animation seconds
 float4 wind;
 uint triangles,roomSlot,buildMesh,curtainOffset;
 uint openOffset,lampCount,localScene,waterTiles;
 uint stridePixels,outputHDR,directOutput,debugView;
 float4 viewRect;
 column_major float4x4 skyToLastClip;
 uint auditUpload,textureStamp,auditW,auditH;
 uint movingScene,motionHistory;
 float2 priorJitter;
 float4 priorEye; // xyz previous camera, w input contains motion tags
 uint4 cacheControl;
 uint cachedWalk,conserveMemory,buildVertices,glassTriangles;
 float4 reserved[11]; // host words 276-319
 float4 playerSamples[20]; // centre and reciprocal squared influence radius
 float4 priorSamples[20];
 float4 paneGrid;   // xz origin, cells per metre
 float4 paneHeight; // y interval, grid valid
 uint4 paneRows[128];
};
#if GPU_INPUT
Texture2D<uint4> planes:register(t4);
#else
ByteAddressBuffer src:register(t0);
#endif
RaytracingAccelerationStructure world:register(t1);
ByteAddressBuffer trianglePaint:register(t2);
Texture2D<float4> result:register(t3);
RWByteAddressBuffer packed:register(u3);
RWTexture2D<float4> color:register(u0);
RWTexture2D<float> depth:register(u1);
RWTexture2D<float2> velocity:register(u2);
RWTexture2D<float4> radiance:register(u4);
RWTexture2D<float4> normalZ:register(u5);
RWTexture2D<float> movingRange:register(u6);
RWTexture2D<unorm float> currentBias:register(u7);
float2 size(){return float2(W,H);}
int2 bound(int2 p){return clamp(p,int2(0,0),int2(W-1,H-1));}
uint idx(int2 p){p=bound(p);return ((H-1-p.y)*W+p.x)*4;}
// The WebGL beauty pass and packed off-screen pigments are display-referred.
// Decode once at each input boundary. All transport and DLSS buffers are linear.
float3 linearize(float3 srgb){
 srgb=saturate(srgb);
 return lerp(srgb/12.92,pow((srgb+.055)/1.055,2.4),step(.04045,srgb));
}
float3 displayRGB(float3 v){
 v=max(v,0.);
 return lerp(12.92*v,1.055*pow(v,1./2.4)-.055,step(.0031308,v));
}
float3 hdr10(float3 value){
 // Rec.709 -> Rec.2020, paper white 203 nits, then SMPTE ST 2084.
 float3 c=mul(float3x3(.627404,.329283,.043313,.069097,.919540,.011363,.016391,.088013,.895596),value);
 float3 y=pow(saturate(c*.0203),2610./16384.);
 return pow((3424./4096.+(2413./128.)*y)/(1.+(2392./128.)*y),2523./32.);
}
float3 rgb(uint u){return linearize(float3(u&255,(u>>8)&255,(u>>16)&255)/255.);}
#if GPU_INPUT
// VideoFrame snapshots are top-down. Load the original bytes as integers,
// including the material tag in alpha. Never filter or transform the data.
float3 readColor(int2 p){return linearize(float3(planes.Load(int3(bound(p),0)).rgb)/255.);}
uint4 readZ(int2 p){return planes.Load(int3(bound(p)+int2(0,H),0));}
float zAt(int2 p){uint3 v=readZ(p).rgb;return (v.r|(v.g<<8)|(v.b<<16))/16777215.;}
uint surfaceAt(int2 p){return readZ(p).a;}
uint colorAlpha(int2 p){return planes.Load(int3(p,0)).a;}
#else
float3 readColor(int2 p){return rgb(src.Load(idx(p)));}
float zAt(int2 p){return (src.Load(W*H*4+idx(p))&0xffffff)/16777215.;}
uint surfaceAt(int2 p){return src.Load(W*H*4+idx(p))>>24;}
uint colorAlpha(int2 p){return src.Load(idx(p))>>24;}
#endif
// The tagged material byte carries horizontal motion and one interior bit.
// The beauty alpha is 255 everywhere except these procedural surfaces.
bool movingPart(int2 p,uint tag,out uint y){
 y=255;
 if(tag<246)y=colorAlpha(p);
 return (y>=132&&y<255)||(y>=9&&y<132&&tag<123);
}
float2 residual(uint x,uint y){
 float2 v=float2(x%123,y-(y<132?9:132))-61.;
 return sign(v)*1.5*(exp2(abs(v)*(1./8.5))-1.);
}
// Approximate the visible avatar with sparse measurements from its already
// posed meshes. Reject the walkable plane before testing the local supports.
// The tiny support radii keep the wall behind a raised sleeve stationary.
bool previousPlayerPosition(float3 p,inout float3 oldP){
 float3 r=p-actor.xyz;
 if(r.y<.009||r.y>actorPose.z||dot(r.xz,r.xz)>1.)return false;
 float3 delta=0.;
 float sum=0.;
 [loop]for(uint j=0;j<min(20u,(uint)actorPose.w);j++){
  float4 anchor=playerSamples[j];
  float3 d=p-anchor.xyz;
  float w=saturate(1.-dot(d,d)*anchor.w);
  if(w>0.){
   float3 shift=priorSamples[j].xyz-anchor.xyz;
   shift.xz+=(actorPose.x-1.)*d.xz+actorPose.y*float2(d.z,-d.x);
   w*=w;delta+=shift*w;sum+=w;
  }
 }
 if(sum<1.e-5)return false;
 oldP=p+delta/sum;
 return true;
}
float3 positionAt(int2 p,float z){
 float2 uv=(float2(p)+.5+jitter.xy)/size();
 float4 a=mul(invVP,float4(uv*float2(2,-2)+float2(-1,1),z*2-1,1));
 return a.xyz/max(1.e-6,a.w);
}
float3 positionAt(int2 p){return positionAt(p,zAt(p));}
float2 screen(float4 q){return q.xy/max(q.w,.001)*float2(.5,-.5)+.5;}
float3 normalAt(int2 i,float3 p,float3 v){
 float3 l=p-positionAt(i-int2(1,0)),r=positionAt(i+int2(1,0))-p;
 float3 u=p-positionAt(i-int2(0,1)),d=positionAt(i+int2(0,1))-p;
 float3 n=cross(dot(d,d)<dot(u,u)?d:u,dot(l,l)<dot(r,r)?l:r);
 n=dot(n,n)<1.e-14?v:normalize(n);
 return dot(n,v)<0?-n:n;
}
float hash(float2 a){return frac(52.9829189*frac(dot(a,float2(.06711056,.00583715))));}
float3 skyRadiance(float3 dir){
 float3 a=lerp(linearize(float3(.64,.81,.965)),linearize(float3(.35,.57,.91)),saturate(dir.y));
 a=lerp(a,linearize(float3(.91,.69,.58)),mood.y*.82);
 a=lerp(a,linearize(float3(.81,.68,.89)),mood.x*.6);
 a*=1.+season.w*float3(.025,.05,.089)-season.z*float3(0.,.023,.058);
 float3 cloud=linearize(float3(.70,.77,.849))*(1.-.56*air.z-.22*saturate(dir.y));
 a=lerp(a,cloud,saturate(air.x));
 return lerp(a,linearize(float3(.10,.15,.30))*(1.-.26*air.x),mood.z);
}
// Every ray is tested against the acceleration structure. The hit's screen
// sample supplies original anime paint where visible, otherwise use its vertex pigment.
float3 hitLight(uint id,float3 p,bool sheltered){

 float4 pr=mul(VP,float4(p,1));
 float2 uv=screen(pr);int2 pixel=int2(uv*size());
 if(pr.w>.1 && all(uv>0) && all(uv<1)){
  float3 at=positionAt(pixel);
  if(length(p-at)<max(.22,.022*pr.w))return readColor(pixel);
 }
 // Only off-camera colour needs seasonal approximation. The visible
 // surface already carries the exact weather response from the game.
 float3 c=rgb(trianglePaint.Load(id*4));
 if(sheltered)return c*lerp(1.,.71,mood.z);
 float cold=land.x*smoothstep(.15,.93,season.w+air.w);
 float3 tint=1.+season.z*float3(.04,-.024,-.092)+season.y*float3(-.027,.038,-.017);
 c=lerp(c*tint*(1.-.18*land.y),float3(.784,.841,.93),.319*cold);
 c=lerp(c,skyRadiance(normalize(p-eye.xyz)),.24*air.y);
 return c*lerp(1.,.165,mood.z)*(1.-.27*air.x);
}
float trace(float3 p,float3 dir,float radius,out uint id){
 RayDesc ray;
 ray.Origin=p;ray.Direction=dir;ray.TMin=.012;ray.TMax=radius;
 RayQuery<RAY_FLAG_FORCE_OPAQUE | RAY_FLAG_SKIP_PROCEDURAL_PRIMITIVES> q;
 // Bit 0 is permanent scenery, bit 1 is the closed curtain, bit 2 the open set.
 q.TraceRayInline(world,RAY_FLAG_NONE,instanceMask,ray);
 while(q.Proceed()){}
 id=0;
 if(q.CommittedStatus()==COMMITTED_TRIANGLE_HIT){id=q.CommittedInstanceID()+q.CommittedPrimitiveIndex();return q.CommittedRayT();}
 return radius;
}
// Direct irradiance depends only on visibility. The first blocking
// triangle suffices. Reflections and bounce still use a closest hit.
bool occluded(float3 p,float3 dir,float radius){
 RayDesc ray;
 ray.Origin=p;ray.Direction=dir;ray.TMin=.012;ray.TMax=radius;
 RayQuery<RAY_FLAG_FORCE_OPAQUE | RAY_FLAG_SKIP_PROCEDURAL_PRIMITIVES | RAY_FLAG_ACCEPT_FIRST_HIT_AND_END_SEARCH> q;
 q.TraceRayInline(world,RAY_FLAG_NONE,instanceMask,ray);
 while(q.Proceed()){}
 if(q.CommittedStatus()!=COMMITTED_TRIANGLE_HIT)return false;
 return q.CommittedRayT()<radius;
}
float3 disk(float angle,float rad,float3 u,float3 v){return (cos(angle)*u+sin(angle)*v)*rad;}
float luminance(float3 x){return dot(x,float3(.2126,.7152,.0722));}
bool liquid(uint kind){return kind==37||kind==109;}
bool nearPane(float3 p){
 #if !GPU_INPUT
 // Cross-check the broad phase against an unculled ray on the CPU-upload
 // side of the full-frame, byte-for-byte texture audit.
 if(auditW==W&&auditH==H)return true;
 #endif
 if(paneHeight.z==0.)return true;
 float2 cell=(p.xz-paneGrid.xy)*paneGrid.zw;
 if(p.y<paneHeight.x||p.y>paneHeight.y||any(cell<0.)||any(cell>=128.))return false;
 uint2 k=uint2(cell);
 return (paneRows[k.y][k.x>>5]&(1u<<(k.x&31)))!=0;
}
// Smooth gradients over triangular cells. Each corner contributes a compact
// radial kernel. The derivative gives a continuous slope without straight ridges.
float2 rippleCorner(float2 delta, int2 cell){
 uint k=asuint(cell.x)*0x9e3779b1u+asuint(cell.y)*0x85ebca77u;
 k=(k^(k>>16))*0x7feb352du;k=(k^(k>>15))*0x846ca68bu;k^=k>>16;
 float2 grad=float2(k&65535u,k>>16)-32767.5;
 grad*=rsqrt(dot(grad,grad));
 float falloff=max(0.,.5-dot(delta,delta));
 return falloff*falloff*falloff*(falloff*grad-8.*dot(grad,delta)*delta);
}
float2 rippleField(float2 p){
 const float skew=.366025404,unskew=.211324865;
 int2 base=(int2)floor(p+(p.x+p.y)*skew);
 float2 a=p-base+(base.x+base.y)*unskew;
 int2 stepDir=a.x>a.y?int2(1,0):int2(0,1);
 return 32.*(rippleCorner(a,base)+rippleCorner(a-stepDir+unskew,base+stepDir)
            +rippleCorner(a-1.+2.*unskew,base+1));
}
// Orient local wavelets around a prevailing wind, then bend and advect the
// crests independently. Suppress detail smaller than a distant pixel.
float2 slope(float2 x,float t,float dist,bool brook,bool lake){
 float2 wind=brook?float2(.976,.218):float2(.393,.920);
 float2 crosswind=float2(wind.y,-wind.x);
 float2 q=float2(dot(x,crosswind),dot(x,wind));
 float time=t*(brook?1.32:lake?1.:.78)*(1.+.12*air.z);
 float2 bend=rippleField(q*.115+time*float2(-.015,-.033));
 q+=bend*float2(.14,.085);
 float2 a=rippleField(q*float2(.285,.58)-time*float2(.034,.245));
 float2 b=rippleField(float2(.55*q.x+.24*q.y,1.28*q.y-.41*q.x)-time*float2(-.15,.44)+13.17);
 float2 c=rippleField(float2(1.23*q.x-.34*q.y,.54*q.x+2.85*q.y)-time*float2(.21,.69)-5.44);
 float2 small=rippleField(q*float2(2.14,5.71)-time*float2(-.16,1.08)+7.138);
 float2 s=a*float2(.009,.016);
 s+=b*float2(.007,.013)*(1.-smoothstep(13.,53.,dist));
 s+=c*float2(.004,.009)*(1.-smoothstep(5.,23.,dist));
 s+=small*float2(.002,.004)*(1.-smoothstep(2.,11.,dist));
 return (s.x*crosswind+s.y*wind)*(brook?1.1:lake?1.:.66)*(1.-.7*smoothstep(23.,89.,dist));
}
// Recover the original painted foliage and sky as well as rigid DXR hits.
// Reject foreground occluders and the water itself when fetching their colors.
float3 waterReflection(float3 p,float3 r,float3 fallback,float dist,out float confidence){
 float3 origin=p+float3(0,.026,0);
 uint prim;float t=trace(origin,r,134.,prim);
 confidence=0;
 float3 reflected=fallback;
 if(t<134.){
  float3 qHit=origin+r*t;
  reflected=hitLight(prim,qHit,false);confidence=1.;
  float4 clipHit=mul(VP,float4(qHit,1));
  float2 uvHit=screen(clipHit);
  if(clipHit.w<0.||any(uvHit<0.)||any(uvHit>1.))
    reflected=lerp(reflected,fallback,.27+mood.z*.54);
 }
 // The cutout leaves and distant landscape are not in the opaque BVH.
 // March against the current frame, then refine the first visible crossing.
 float prev=.035;
 [loop]for(int j=0;j<17;j++){
  float d=min(t,prev*1.48+.087);
  float4 q=mul(VP,float4(origin+r*d,1));
  float2 uv=screen(q);
  if(q.w<=.01||any(uv<0)||any(uv>=1))break;
  int2 px=int2(uv*size());
  float z=zAt(px);
  if(z<.999998&&q.z/q.w>=z*2.-1.&&!liquid(surfaceAt(px))){
   float lo=prev,hi=d;
   [unroll]for(int k=0;k<4;k++){
    float mid=(lo+hi)*.5;
    float4 a=mul(VP,float4(origin+r*mid,1));
    int2 m=int2(screen(a)*size());
    if(a.z/a.w>=zAt(m)*2.-1.)hi=mid;else lo=mid;
   }
   float3 at=origin+r*hi;
   int2 checkPx=int2(screen(mul(VP,float4(at,1)))*size());
   float3 seen=positionAt(checkPx);
   float error=length(seen-at);
   if(!liquid(surfaceAt(checkPx))&&seen.y>p.y-.04&&error<.15+.034*(dist+hi)){
    float border=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
    float blend=smoothstep(.001,.032,border);
    confidence=lerp(confidence,1.,blend);return lerp(reflected,readColor(checkPx),blend);
   }
  }
  prev=d;if(d>=t)break;
 }
 if(confidence<.5){
  float4 proj=mul(VP,float4(r,0));
  float2 uv=screen(proj);
  if(proj.w>0&&all(uv>0)&&all(uv<1)){
   int2 px=int2(uv*size());
   if(!liquid(surfaceAt(px))&&length(positionAt(px)-eye.xyz)>dist+5.){
    float border=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
    float blend=smoothstep(.001,.045,border);
    reflected=lerp(fallback,readColor(px),blend);
    confidence=.68*blend;
   }
  }
 }
 return reflected;
}
float3 flowingWater(float3 p,float3 v,float dist,float3 paint,bool brook){
 bool lake=abs(p.y+19.4)<.18;
 float2 wave=slope(p.xz,jitter.w,dist,brook,lake)*(.968+.061*wind.z+.15*air.z);
 float3 n=normalize(float3(-wave.x,1.,-wave.y));
 float3 r=reflect(-v,n);r.y=max(.009,r.y);r=normalize(r);
 float fres=pow(1.-saturate(dot(v,n)),3.);
 float3 sky=skyRadiance(r);
 float confidence;
 float3 image=waterReflection(p,r,sky,dist,confidence);
 float wet=brook?.56:1.;
 float amount=wet*(.18+.56*fres)*lerp(.65,1.,confidence)*(1.-.27*air.y);
 float3 direct=mood.z>.5?normalize(float3(.43,.64,.47)):sun.xyz;
 // Soft light on the water between reflections. Keep the existing diffuse
 // exposure for a flat patch and bound deviations at grazing angles.
 float transmitted=clamp(dot(n,direct)-direct.y,-.042,.042);
 float3 body=paint*float3(.87,.985,1.025)*(1.+.83*wet*transmitted);
 float3 c=lerp(body,image*float3(.90,.975,1.0),amount);
 float spec=saturate(dot(r,direct));
 float3 tint=lerp(lerp(float3(1.,.98,.89),float3(1.,.68,.39),mood.y),float3(.43,.62,1.),mood.z);
 // No scattered glints. Limit direct sun to a broad, soft response.
 float streak=.059*pow(spec,64.)*(1.-saturate(air.x));
 c+=tint*wet*streak*lerp(1.,.32,mood.z);
 return lerp(paint,saturate(c),1.-smoothstep(55.,112.,dist));
}
[numthreads(8,8,1)]
void light(uint3 tid:SV_DispatchThreadID){
 int2 i=tid.xy;if(i.x>=W||i.y>=H)return;
 if(!directOutput&&all(i==0))packed.Store(stridePixels*OH*4,0);
 float z=zAt(i);
 float3 p=positionAt(i,z);
 float dist=length(eye.xyz-p);float3 V=normalize(eye.xyz-p);
 depth[i]=z;
 float3 oldP=p;
 float dynamic=0;
 if(actor.w>0.&&z<1.)dynamic=previousPlayerPosition(p,oldP)?1.:0.;
 // Sky is at infinity. Project a direction (w=0) through the previous
 // unjittered VP. Camera translation must never move the stars.
 float2 samplePixel=float2(i)+.5+jitter.xy;
 float2 uv=samplePixel/size();
 bool sky=(z>=1.);
 float4 prevClip;
 if(sky){
  prevClip=mul(skyToLastClip,float4(uv*float2(2,-2)+float2(-1,1),0.,1.));
 }else prevClip=mul(prevVP,float4(oldP,1.));
 float2 mv=screen(prevClip)*size()-samplePixel;
 uint kind=surfaceAt(i);
 float trackedDepth=0.;
 if(priorEye.w>0.){
  uint y;
  bool tracked=movingPart(i,kind,y);
  bool clipped=false;
  if(tracked){
   float2 delta=residual(kind,y);
   clipped=any(abs(delta)>200.);
   kind=y<132?225:(kind>=123?201:255);
   trackedDepth=min(dist,64000.);
   // The residual is already in the previous camera's pixel space.
   if(!clipped&&!sky)mv+=delta;
  }
  float bias=0.;
  if(movingScene&&motionHistory&&!reset){
   // Previous texel centres were sampled at their own Halton offset.
   int2 q=int2(floor(samplePixel+mv-priorJitter));
   bool valid=prevClip.w>.0001&&all(q>=0)&&all(q<int2(W,H));
   float range=valid?movingRange[bound(q)]:0.;
   // Clear newly uncovered backdrop and reject moving silhouettes at a
   // different depth. Keep ordinary static history and water unchanged.
   if(tracked){
    float tolerance=max(.08,.028*range)+.005*jitter.z;
    float gap=abs(range-distance(p,priorEye.xyz));
    bias=(clipped||range<=0.)?1.:smoothstep(tolerance,tolerance*2.,gap);
   }else if(range>0.)bias=1.;
  }
  if(movingScene)currentBias[i]=bias;
 }
 velocity[i]=(reset||prevClip.w<=.0001)?0:clamp(mv,-size(),size());
 // The resolve filter uses RGB only. Carry the classified range here so
 // resolve need not read either input plane again to identify a silhouette.
 // Local walks already shade water with a mirrored scene. Retain its colour
 // and reprojection without smudging reflections with ground AO or snow.
 bool inside=mood.w>.5||(localScene&&kind==201);
 bool market=localScene&&sun.w==5.;
 bool dry=inside||(localScene&&(kind==225||kind==235));
 if(!localScene&&!mood.w&&instanceMask&&liquid(kind)&&z<.999998&&dist<112.&&V.y>0.){
  float3 paint=readColor(i);
  float3 c=flowingWater(p,V,dist,paint,kind==109);
  radiance[i]=float4(c-paint,0.);
  normalZ[i]=float4(0.,1.,0.,-dist);
  return;
 }
 if((localScene&&kind==163)||!instanceMask||z>.999998||dist>72.||dist<.14){
  radiance[i]=float4(0,0,0,trackedDepth);
  normalZ[i]=float4(0,0,0,min(64000.,dist));
  return;
 }
 float3 N=normalAt(i,p,V);
 normalZ[i]=float4(N,dist);
 float3 up=abs(N.y)<.94?float3(0,1,0):float3(1,0,0);
 float3 U=normalize(cross(N,up)),B=cross(N,U);
 float3 origin=p+N*clamp(.009+dist*.0015,.012,.075);
 float seed=hash(float2(i))*6.2831853;
 float ao=0;float3 bounce=0;
 float3 albedo=readColor(i);
 float l=luminance(albedo);
 float wet=dry?0.:land.y*smoothstep(.21,.9,N.y)*(1.-land.x);
 float snow=dry?0.:land.x*smoothstep(.3,.87,N.y);
 float farFade=(1.-smoothstep(26.,72.,dist))*exp(dry?0.:-dist*(.013*air.y+.004*air.z));
 const int samples=4;
 [unroll]for(int j=0;j<samples;++j){
  float a=(j+.18+.64*hash(i.yx+12.7))/float(samples);
  float3 dir=disk(seed+2.39996*j,sqrt(a),U,B)+N*sqrt(1.-a);
  uint id;float t=trace(origin,dir,4.7,id);
  if(t<4.7){
   float proximity=1-smoothstep(.05,1.65,t);
   ao+=proximity/float(samples);
   float3 h=hitLight(id,origin+dir*t,dry);
   bounce+=h*(1-smoothstep(.1,4.7,t))/float(samples);
  }
 }
 float3 diff=-albedo*(inside?.397:.49)*ao*(1.-.29*snow)*float3(1.05,1.,.87);
 // A single radiance bounce, retaining the original shade boundaries.
 diff+=albedo*bounce*.56*(1.-.65*l)*(dry?1.:1.-.25*air.x+.131*snow);
 if(!dry && mood.z<.5){
  float f=dot(N,sun.xyz);
  if(f>.035){
   float3 S=normalize(sun.xyz+disk(seed,.019,U,B));
   bool blocked=occluded(origin,S,28.);
   float3 warm=lerp(float3(1.,.85,.63),float3(1.,.62,.35),mood.y);
   float nd=smoothstep(.03,.67,f);
   float3 delta=blocked?-albedo*float3(.211,.169,.093):warm*(.158+.078*mood.y)*albedo*(1.-.66*l);
   float clearSky=1.-saturate(.94*air.x+.25*air.y);
   diff+=nd*delta*clearSky*(1.-.24*snow);
   if(!blocked)diff+=warm*.024*wet*pow(saturate(dot(reflect(-V,N),S)),54.)*clearSky;
  }
 }
 // Select by irradiance at this receiver. The host already culled by view,
 // solid angle and power. Stop at the actual radius and trace only two rays.
 float lampMix=localScene?(inside?.763+.311*mood.z:market?.616+.256*mood.z:mood.z+.31*mood.y):
                            (inside?0.:mood.z+.22*mood.y);
 if(lampMix>.005&&lampCount){
  float weight=0,second=0,bestFlux=0,nextFlux=0;
  uint sourceIndex=0,secondary=0;
  [loop]for(uint k=0;k<min(lampCount,16u);k++){
   float3 delta=lights[k].xyz-origin;
   float d2=dot(delta,delta);
   float radius=max(lightColorRadius[k].w,.25);
   float rr=d2/(radius*radius);
   if(rr>=1.)continue;
   float facing=saturate(dot(delta,N)*rsqrt(.045+d2));
   float w=lights[k].w*facing*(1.-rr)*(1.-rr)/(1.+4.6*rr);
   // Rank with photometric luminance, keep chromatic energy for shading.
   float flux=w*luminance(lightColorRadius[k].rgb);
   if(flux>bestFlux){
    nextFlux=bestFlux;second=weight;secondary=sourceIndex;
    bestFlux=flux;weight=w;sourceIndex=k;
   }else if(flux>nextFlux){nextFlux=flux;second=w;secondary=k;}
  }
  [unroll]for(int lobe=0;lobe<2;lobe++){
   uint li=lobe?secondary:sourceIndex;
   float3 L=lights[li].xyz-origin;
   float len=length(L),strength=lobe?second:weight;
   if(strength>.005&&len>.15){
    float3 dir=normalize(L+disk(seed+lobe*2.4,min(.078,len*.024),U,B));
    // A hand modelled fixture surrounds the point light. Stop at its
    // diffuser rather than intersecting the last few cm of frosted glass.
    // A close receiver never skips more than a third of the segment.
    float shell=localScene?clamp(.046*lightColorRadius[li].w,.065,.38):.063;
    float reach=len-min(.33*len,shell);
    bool blocked=occluded(origin,dir,reach);
    float3 lamp=lightColorRadius[li].rgb;
    float energy=lampMix*(strength/(1.+.53*(weight+second)))*exp(dry?0.:-len*(.071*air.y+.022*air.z));
    // The original local fill is in the supplied image. Add a restrained
    // line-of-sight correction and wet glint, not a second full lamp.
    float lobeWet=wet*pow(saturate(dot(reflect(-V,N),dir)),32.);
    float3 reflected=lamp*(albedo*.41+.015+.052*lobeWet);
    diff+=energy*(localScene?.72:1.)*(!blocked?reflected:-.238*albedo);
   }
  }
 }
 // The glass pass is separate from water, which uses the raster material ID.
 // Transparent raster panes are not opaque BVH geometry. Skip the eye
 // probe entirely if this particular structure has no tagged glass.
 if(glassTriangles&&!inside&&dist<55.&&nearPane(p)){
  uint prim;float t=trace(eye.xyz,-V,dist+.25,prim);
  if(abs(t-dist)<.2&&(trianglePaint.Load(prim*4)>>24)==1){
   float3 R=normalize(reflect(-V,N)+disk(seed,.012,U,B));
   uint k;float hit=trace(origin,R,70.,k);
   float3 r=hit<70.?hitLight(k,origin+R*hit,dry):skyRadiance(R);
   diff+=(r-albedo)*(.16+.31*pow(1.-saturate(dot(V,N)),4.));
  }
 }
 radiance[i]=float4(clamp(diff,-min(albedo*.62,.31),.212)*farFade*(1.-.57*dynamic),trackedDepth);
}
// One clamped two-pixel border per workgroup. Even the last partial
// group participates in the fetch and barrier before leaving the frame.
groupshared float4 blockNormal[12*12];
groupshared float3 blockLight[12*12];
[numthreads(8,8,1)]
void resolve(uint3 tid:SV_DispatchThreadID,uint3 local:SV_GroupThreadID,uint lane:SV_GroupIndex){
 int2 i=tid.xy;
 int centre=(int(local.y)+2)*12+int(local.x)+2;
 int2 topLeft=i-int2(local.xy)-2;
 for(uint j=lane;j<144;j+=64){
  int2 v=bound(topLeft+int2(j%12,j/12));
  blockNormal[j]=normalZ[v];blockLight[j]=radiance[v].rgb;
 }
 GroupMemoryBarrierWithGroupSync();
 if(i.x>=W||i.y>=H)return;
 if(movingScene||(debugView==3&&priorEye.w>0.)){
  float trackedDepth=radiance[i].w;
  // light() finishes all reads before this dispatch replaces history. In
  // the optional dual-backend comparison, only the second pass commits it.
  #if !GPU_INPUT
  if(!auditW)
  #endif
  if(movingScene)movingRange[i]=trackedDepth;
  if(debugView==3){
   float2 xy=velocity[i]*8.+128.;
   float bias=0.;
   if(movingScene)bias=currentBias[i];
   float bits=(trackedDepth>0.?128.:0.)+(bias>.5?64.:0.)+(depth[i]>=1.?32.:0.);
   color[i]=float4(linearize(float3(xy,bits)/255.),1.);
   return;
  }
 }
 if(debugView==2){
  // QA: send unlit linear input through the real FP16 and display pipeline.
  color[i]=float4(readColor(i),1.);
  return;
 }
 if(debugView==1){
  // Native test view encodes signed velocity (1/8 px per code value).
  float2 xy=velocity[i]*8.+128.;
  color[i]=float4(linearize(float3(xy/255.,depth[i]>=1.?1.:0.)),1.);
  return;
 }
 float4 n=blockNormal[centre];float3 sum=0.;float weight=0.;
 if(n.w<0.){
  if(!directOutput&&((i.x|i.y)&7)==0)packed.InterlockedAdd(stridePixels*OH*4,1);
  // Suppress isolated bright taps before temporal reconstruction. Use
  // neighbors on the same water layer, never a bright bank or a bridge.
  float3 center=readColor(i)+blockLight[centre];
  float3 neighbors=0.;float taps=0.;
  [unroll]for(int q=-1;q<=1;q++){
   [unroll]for(int a=-1;a<=1;a++){
    int b=centre+a+q*12;
    if((a!=0||q!=0)&&blockNormal[b].w<0.&&abs(blockNormal[b].w-n.w)<.08-.035*n.w){
     neighbors+=readColor(bound(i+int2(a,q)))+blockLight[b];taps++;
    }
   }
  }
  if(taps>2.){
   float3 avg=neighbors/taps;
   float gap=luminance(center-avg);
   center=lerp(center,avg,.21+.76*smoothstep(.052,.19,gap));
  }
  color[i]=float4(saturate(center),1.);
  return;
 }
 if(instanceMask&&dot(n.xyz,n.xyz)>.1){
  [unroll]for(int y=-2;y<=2;y++){
   [unroll]for(int x=-2;x<=2;x++){
     int b=centre+x+y*12;
     float4 v=blockNormal[b];
    float norm=saturate(dot(n.xyz,v.xyz));
    float w=norm*norm*exp2(-.32*(x*x+y*y)-abs(n.w-v.w)/(.022+n.w*.011));
    sum+=blockLight[b]*w;weight+=w;
   }
  }
 }
 float3 c=readColor(i);
 float3 d=sum/max(weight,.001);
 // Keep ink-black lines, emissive cores and the original palette.
 float keep=smoothstep(.0008,.019,luminance(c))*(1.-.83*smoothstep(.59,.98,luminance(c)));
 color[i]=float4(clamp(c+d*keep,0.,1.18),1);
}
[numthreads(8,8,1)]
void finish(uint3 tid:SV_DispatchThreadID){
 uint2 i=tid.xy;if(i.x>=OW||i.y>=OH)return;
 uint2 samplePos=upscale?i:min(uint2(W-1,H-1),uint2((i+.5)*size()/float2(OW,OH)));
 float3 v=result[samplePos].rgb;
 // Bring back fine painted edges after reconstruction with bounded contrast.
 if(upscale){
  int2 p=samplePos,hi=int2(OW-1,OH-1);
  float3 a=result[max(p-int2(1,0),0)].rgb,b=result[min(p+int2(1,0),hi)].rgb;
  float3 c1=result[max(p-int2(0,1),0)].rgb,d=result[min(p+int2(0,1),hi)].rgb;
  float3 avg=(a+b+c1+d)*.25;
  float3 delta=v-avg;
  float gain=(W<OW?.62:.32)*(1.-.75*smoothstep(.12,.36,abs(luminance(delta))));
  float3 limit=min(.057,.007+.105*v);
  v+=clamp(delta*gain,max(-limit,-.33*v),limit);
 }
 uint offset=(i.x+i.y*stridePixels)*4;
 if(outputHDR){
  uint3 c=(uint3)round(1023.*saturate(hdr10(v)));
  packed.Store(offset,c.x|(c.y<<10)|(c.z<<20)|0xc0000000);
 }else{
  uint3 c=(uint3)round(saturate(displayRGB(v))*255.);
  packed.Store(offset,c.x|(c.y<<8)|(c.z<<16)|0xff000000);
 }
}
