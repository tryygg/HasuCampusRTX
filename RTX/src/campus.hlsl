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
 float4 actor; // world-space center and radius
 float4 lastActor;
 float4 lightColorRadius[16];
};
ByteAddressBuffer src:register(t0);
RaytracingAccelerationStructure world:register(t1);
ByteAddressBuffer verts:register(t2);
Texture2D<float4> result:register(t3);
RWByteAddressBuffer packed:register(u3);
RWTexture2D<float4> color:register(u0);
RWTexture2D<float> depth:register(u1);
RWTexture2D<float2> velocity:register(u2);
RWTexture2D<float4> radiance:register(u4);
RWTexture2D<float4> normalZ:register(u5);
float2 size(){return float2(W,H);}
int2 bound(int2 p){return clamp(p,int2(0,0),int2(W-1,H-1));}
uint idx(int2 p){p=bound(p);return ((H-1-p.y)*W+p.x)*4;}
float3 rgb(uint u){return float3(u&255,(u>>8)&255,(u>>16)&255)/255.;}
float3 readColor(int2 p){return rgb(src.Load(idx(p)));}
float zAt(int2 p){return (src.Load(W*H*4+idx(p))&0xffffff)/16777215.;}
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
 float3 a=lerp(float3(.64,.81,.965),float3(.35,.57,.91),saturate(dir.y));
 a=lerp(a,float3(.91,.69,.58),mood.y*.82);
 a=lerp(a,float3(.81,.68,.89),mood.x*.6);
 return lerp(a,float3(.10,.15,.30),mood.z);
}
// Every ray is tested against the acceleration structure. The hit's screen
// sample supplies original anime paint where visible, otherwise use its vertex pigment.
float3 hitLight(uint id,float3 p){
 uint mat=verts.Load(id*48+12);
 float3 c=rgb(mat);
 float4 pr=mul(VP,float4(p,1));
 float2 uv=screen(pr);int2 pixel=int2(uv*size());
 if(pr.w>.1 && all(uv>0) && all(uv<1)){
  float3 at=positionAt(pixel);
  if(length(p-at)<max(.22,.022*pr.w))return readColor(pixel);
 }
 return c*lerp(1.,.44,mood.z);
}
float trace(float3 p,float3 dir,float radius,out uint id){
 RayDesc ray;
 ray.Origin=p;ray.Direction=dir;ray.TMin=.012;ray.TMax=radius;
 RayQuery<RAY_FLAG_FORCE_OPAQUE> q;
 // Bit 0 is permanent scenery, bit 1 is the closed curtain, bit 2 the open set.
 q.TraceRayInline(world,RAY_FLAG_NONE,instanceMask,ray);
 while(q.Proceed()){}
 id=0;
 if(q.CommittedStatus()==COMMITTED_TRIANGLE_HIT){id=q.CommittedInstanceID()+q.CommittedPrimitiveIndex();return q.CommittedRayT();}
 return radius;
}
float3 disk(float angle,float rad,float3 u,float3 v){return (cos(angle)*u+sin(angle)*v)*rad;}
float luminance(float3 x){return dot(x,float3(.2126,.7152,.0722));}
uint surfaceAt(int2 i){return src.Load(W*H*4+idx(i))>>24;}
bool liquid(uint kind){return kind==37||kind==109;}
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
 float time=t*(brook?1.32:lake?1.:.78);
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
  reflected=hitLight(prim,qHit);confidence=1.;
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
 float2 wave=slope(p.xz,jitter.w,dist,brook,lake);
 float3 n=normalize(float3(-wave.x,1.,-wave.y));
 float3 r=reflect(-v,n);r.y=max(.009,r.y);r=normalize(r);
 float fres=pow(1.-saturate(dot(v,n)),3.);
 float3 sky=skyRadiance(r);
 float confidence;
 float3 image=waterReflection(p,r,sky,dist,confidence);
 float wet=brook?.56:1.;
 float amount=wet*(.24+.55*fres)*lerp(.65,1.,confidence);
 float3 direct=mood.z>.5?normalize(float3(.43,.64,.47)):sun.xyz;
 // Soft light on the water between reflections. Keep the existing diffuse
 // exposure for a flat patch and bound deviations at grazing angles.
 float transmitted=clamp(dot(n,direct)-direct.y,-.042,.042);
 float3 body=paint*float3(.87,.985,1.025)*(1.+.83*wet*transmitted);
 float3 c=lerp(body,image*float3(.90,.975,1.0),amount);
 float spec=saturate(dot(r,direct));
 float3 tint=lerp(lerp(float3(1.,.98,.89),float3(1.,.68,.39),mood.y),float3(.43,.62,1.),mood.z);
 // No scattered glints. Limit direct sun to a broad, soft response.
 float streak=.075*pow(spec,64.);
 c+=tint*wet*streak*lerp(1.,.32,mood.z);
 return lerp(paint,saturate(c),1.-smoothstep(55.,112.,dist));
}
[numthreads(8,8,1)]
void light(uint3 tid:SV_DispatchThreadID){
 int2 i=tid.xy;if(i.x>=W||i.y>=H)return;
 if(all(i==0))packed.Store(OW*OH*4,0);
 float z=zAt(i);
 float3 p=positionAt(i,z);
 float dist=length(eye.xyz-p);float3 V=normalize(eye.xyz-p);
 depth[i]=z;
 float3 oldP=p;
 float dynamic=0;
 if(actor.w>0&&distance(actor.xyz,p)<actor.w){
  oldP+=lastActor.xyz-actor.xyz;dynamic=1;
 }
 float2 prev=screen(mul(prevVP,float4(oldP,1)));
 float2 mv=prev*size()-(float2(i)+.5+jitter.xy);
 velocity[i]=reset?0:clamp(mv,-size(),size());
 radiance[i]=float4(0,0,0,0);
 normalZ[i]=float4(0,0,0,dist);
 uint kind=surfaceAt(i);
 if(!mood.w&&instanceMask&&liquid(kind)&&z<.999998&&dist<112.&&V.y>0.){
  float3 paint=readColor(i);
  float3 c=flowingWater(p,V,dist,paint,kind==109);
  radiance[i]=float4(c-paint,0.);
  normalZ[i]=float4(0.,1.,0.,-dist);
  return;
 }
 if(!instanceMask||z>.999998||dist>72.||dist<.14)return;
 float3 N=normalAt(i,p,V);
 normalZ[i]=float4(N,dist);
 float3 up=abs(N.y)<.94?float3(0,1,0):float3(1,0,0);
 float3 U=normalize(cross(N,up)),B=cross(N,U);
 float3 origin=p+N*clamp(.009+dist*.0015,.012,.075);
 float seed=hash(float2(i))*6.2831853;
 float ao=0;float3 bounce=0;
 float3 albedo=readColor(i);
 float l=luminance(albedo);
 float farFade=1-smoothstep(26.,72.,dist);
 const int samples=4;
 [unroll]for(int j=0;j<samples;++j){
  float a=(j+.18+.64*hash(i.yx+12.7))/float(samples);
  float3 dir=disk(seed+2.39996*j,sqrt(a),U,B)+N*sqrt(1.-a);
  uint id;float t=trace(origin,dir,4.7,id);
  if(t<4.7){
   float proximity=1-smoothstep(.05,1.65,t);
   ao+=proximity/float(samples);
   float3 h=hitLight(id,origin+dir*t);
   bounce+=h*h*(1-smoothstep(.1,4.7,t))/float(samples);
  }
 }
 float3 diff=-albedo*(.29-.055*mood.w)*ao*float3(1.05,1.,.87);
 // A single radiance bounce, retaining the original shade boundaries.
 diff+=sqrt(max(albedo,0))*(bounce*.26)*(1-.6*l);
 if(!mood.w && mood.z<.5){
  float f=dot(N,sun.xyz);
  if(f>.035){
   uint k;float3 S=normalize(sun.xyz+disk(seed,.019,U,B));
   float hit=trace(origin,S,28.,k);
   float3 warm=lerp(float3(1.,.85,.63),float3(1.,.62,.35),mood.y);
   float nd=smoothstep(.03,.67,f);
   float3 delta=hit<28.?-albedo*float3(.118,.09,.047):warm*(.08+.044*mood.y)*albedo*(1.-.66*l);
   diff+=nd*delta;
  }
 }
 // Finite lamps from the original light atlas. Only add light with line of sight.
 if(mood.z>.5&&!mood.w){
  float weight=0,second=0;uint sourceIndex=0,secondary=0;
  [loop]for(uint k=0;k<16;k++){
   float3 delta=lights[k].xyz-origin;
   float d2=dot(delta,delta);
   float radius=clamp(lightColorRadius[k].w,2.,10.);
   float w=lights[k].w*max(0,dot(delta,N))*rsqrt(.1+d2)/(1.+d2*4./(radius*radius));
   if(w>weight){second=weight;secondary=sourceIndex;weight=w;sourceIndex=k;}
   else if(w>second){second=w;secondary=k;}
  }
  [unroll]for(int lobe=0;lobe<2;lobe++){
   uint li=lobe?secondary:sourceIndex;
   float3 L=lights[li].xyz-origin;
   float len=length(L),strength=lobe?second:weight;uint k;
   if(strength>.005&&len>.15){
    float t=trace(origin,normalize(L+disk(seed+lobe*2.4,.085,U,B)),len-.06,k);
    float3 lamp=lightColorRadius[li].rgb;
    float energy=min(strength*weight/max(.001,weight+second),1.35);
    diff+=energy*(t>=len-.06?lamp*sqrt(albedo)*.216:-.16*albedo);
   }
  }
 }
 // The glass pass is separate from water, which uses the raster material ID.
 if(!mood.w&&dist<55.){
  uint prim;float t=trace(eye.xyz,-V,dist+.25,prim);
  uint tag=verts.Load(prim*48+12)>>24;
  if(tag==1&&abs(t-dist)<.2){
   float3 R=normalize(reflect(-V,N)+disk(seed,.012,U,B));
   uint k;float hit=trace(origin,R,70.,k);
   float3 r=hit<70.?hitLight(k,origin+R*hit):skyRadiance(R);
   diff+=(r-albedo)*(.16+.31*pow(1.-saturate(dot(V,N)),4.));
  }
 }
 radiance[i]=float4(clamp(diff,-.19,.17)*farFade*(1.-.57*dynamic),ao);
}
[numthreads(8,8,1)]
void resolve(uint3 tid:SV_DispatchThreadID){
 int2 i=tid.xy;if(i.x>=W||i.y>=H)return;
 float4 n=normalZ[i];float3 sum=0.;float weight=0.;
 if(n.w<0.){
  if(((i.x|i.y)&7)==0)packed.InterlockedAdd(OW*OH*4,1);
  // Suppress isolated bright taps before temporal reconstruction. Use
  // neighbors on the same water layer, never a bright bank or a bridge.
  float3 center=readColor(i)+radiance[i].rgb;
  float3 neighbors=0.;float taps=0.;
  [unroll]for(int q=-1;q<=1;q++){
   [unroll]for(int a=-1;a<=1;a++){
    int2 b=bound(i+int2(a,q));
    if((a!=0||q!=0)&&normalZ[b].w<0.&&abs(normalZ[b].w-n.w)<.08-.035*n.w){
     neighbors+=readColor(b)+radiance[b].rgb;taps++;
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
    int2 b=bound(i+int2(x,y));
    float4 v=normalZ[b];
    float norm=saturate(dot(n.xyz,v.xyz));
    float w=norm*norm*exp2(-.32*(x*x+y*y)-abs(n.w-v.w)/(.022+n.w*.011));
    sum+=radiance[b].rgb*w;weight+=w;
   }
  }
 }
 float3 c=readColor(i);
 float3 d=sum/max(weight,.001);
 // Keep ink-black lines, emissive cores and the original palette.
 float keep=smoothstep(.01,.15,luminance(c))*(1.-.83*smoothstep(.78,.99,luminance(c)));
 color[i]=float4(saturate(c+d*keep),1);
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
  v+=clamp(delta*gain,-.044,.044);
 }
 uint3 c=(uint3)round(saturate(v)*255.);
 packed.Store((i.x+i.y*OW)*4,c.x|(c.y<<8)|(c.z<<16)|0xff000000);
}
