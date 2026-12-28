// The FP16 surface is never displayed directly. Finite, normal halves
// outside [0,1] carry the motion residual and coverage. Leave RGB and
// the full 24-bit depth untouched. The two final byte planes split this code.
export const motion=`
#ifdef TRACK_MOTION
in vec4 priorPart;
uniform vec4 motionFrame;
uniform mat4 motionClip;
float trackedAlpha(float material,vec3 wp){
 if(priorPart.w<.0001)return material;
 vec4 before=motionClip*vec4(priorPart.xyz,1.);
 vec4 fixedPoint=motionClip*vec4(wp,1.);
 vec2 delta=(before.xy/max(.0001,before.w)-fixedPoint.xy/max(.0001,fixedPoint.w))*motionFrame.xy;
 // Avoid tagging stationary leaves as a new moving silhouette. No residual
 // under half a code step could survive quantisation in either axis.
 #if defined(UTATSU_WIND) || defined(FLORA) || defined(NOREN) || defined(WALK_PENDANT)
   if(max(abs(delta.x),abs(delta.y))<.062)return material;
 #else
   if((inkLayer==1||inkLayer==4)&&max(abs(delta.x),abs(delta.y))<.062)return material;
 #endif
 // Compand the residual only. Camera motion is reconstructed at full precision.
 vec2 steps=sign(delta)*round(8.5*log2(1.+abs(delta)/1.5));
 if(min(before.w,fixedPoint.w)<.0001)steps=vec2(61.);
 uvec2 q=uvec2(clamp(steps,-61.,61.)+61.);
 uint tag=uint(round(material*255.));
 if(tag==225u)return unpackHalf2x16(16384u+q.x+123u*q.y).x;
 if(tag!=201u&&tag!=255u)return material;
 uint index=q.x+246u*q.y+(tag==201u?123u:0u);
 return -unpackHalf2x16(1024u+index).x;
}
#endif
`;

export const motionOutput=`
 uniform vec4 motionFrame;
 float presentAlpha(float tag){
  if(motionFrame.w>.5){
   if(tag<0.)return float(132u+(packHalf2x16(vec2(-tag,0.))-1024u)/246u)/255.;
   if(tag>=2.)return float(9u+(packHalf2x16(vec2(tag,0.))-16384u)/123u)/255.;
  }
  return 1.;
 }
`;
