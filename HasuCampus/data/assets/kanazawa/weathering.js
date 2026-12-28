// The rain pass already renders a topographic depth tile centred on the
// walker. Share that same texture with local roofs, paths and low stonework.
// Nothing in this module is bound to the school or its stage installations.
export function attachWeather(scene,shared){
 const cell=shared.walkCell={value:new Float32Array(4)};
 const depth=shared.walkTop={value:null};
 scene.userData.walkExposure=(texture,x,z)=>{
  depth.value=texture;
  cell.value.set([x,z,1/64,texture?1:0]);
 };
}

export const groundWeather=`
uniform sampler2D walkTop;
uniform vec4 walkCell;
float walkCover=1.;

// Height is stored along a downward ortho camera with camera.up = -Z.
// Ease at tile borders so replacing the rolling tile never draws a square.
float openAbove(vec2 uv,float h){
 float z=textureLod(walkTop,uv,0.).r;
 float dz=159.9-z*319.9-h;
 return 1.-smoothstep(.095,.285,dz);
}
// Both the park and downtown share this shelter test. Keep walkCover
// independent of the finish: the native temporal pass reads the same mask.
float walkExposure(vec3 p){
 if(walkCell.w<.5)return 1.;
 vec2 uv=(p.xz-walkCell.xy)*vec2(walkCell.z,-walkCell.z)+.5;
 float edge=max(abs(uv.x-.5),abs(uv.y-.5));
 if(edge>=.488)return 1.;
 // Filter exposure after comparing height. Filtering the raw depths can
 // bridge a branch and the ground, leaving square holes under snowy pines.
 vec2 size=vec2(textureSize(walkTop,0)),pos=uv*size-.5;
 vec2 cell=(floor(pos)+.5)/size,dx=vec2(1./size.x,0.),dy=vec2(0.,1./size.y);
 vec2 f=fract(pos);
 float a=mix(openAbove(cell,p.y),openAbove(cell+dx,p.y),f.x);
 float b=mix(openAbove(cell+dy,p.y),openAbove(cell+dx+dy,p.y),f.x);
 float reach=mix(a,b,f.y);
 return mix(reach,1.,smoothstep(.31,.488,edge));
}

#ifdef wxGround
// The summit supplies its own finish through the local wxGround macro.
// Use the same roof mask but do not add a second puddle or snow layer.
vec3 walkGround(vec3 c,vec3 p,vec3 n,float night,float dusk){
 if(n.y<.09||wxLand.x+wxLand.y<.001)return c;
 walkCover=walkExposure(p);
 if(walkCover<.001)return c;
 return mix(c,wxGround(c,p,n,night,dusk),walkCover);
}
#else
// One short stroke per impact. Each ring stays inside its own rotated
// cell. Vary the centre, start and radius so the rain cannot reveal a grid.
float walkRing(vec2 p,float range){
 vec2 cell=mat2(2.017,-1.163,1.163,2.017)*p;
 float seed=wxRandom(floor(cell));
 vec2 q=fract(cell)-.5-(fract(vec2(19.31,7.23)*seed)-.5)*.317;
 float age=fract(wxLand.w*1.84+seed*29.);
 float dr=length(q)-(.194+.082*seed)*age;
 float width=.032+.0016*range;
 float wave=1.-smoothstep(.006,width,abs(dr));
 float wake=1.-smoothstep(.006,width,abs(dr+.044));
 return (wave-.36*wake)*smoothstep(.0,.11,age)*(1.-age)*
        smoothstep(.36,.65,seed)*(1.-smoothstep(8.,16.,range));
}

// Porous soil holds the dark wash but reflects little of the sky.
// Share the same broad and fine fields between wet stone and settling
// snow. The campus weather shader and its colour controls are unchanged.
vec3 walkGround(vec3 c,vec3 p,vec3 n,float night,float dusk,float porous,vec3 glow){
 if(n.y<.09||wxLand.x+wxLand.y<.001)return c;
 walkCover=walkExposure(p);
 float up=smoothstep(.22,.87,n.y);
 if(up*walkCover<.001)return c;
 vec3 dry=c;
 float broad=wxNoise(p.xz*.89+p.y*1.2),grain=wxNoise(p.xz*11.);
 float wet=wxLand.y*up;
 if(wet>.002){
   vec3 eye=cameraPosition-p;
   float range=max(.01,length(eye));
   float f=1.-clamp(abs(dot(eye,n))/range,0.,1.);
   float basin=smoothstep(.41,.76,broad+.18*grain);
   float rain=wxAir.z;
   // High spots dry first. A narrow sky wash lingers in the low spots.
   float drying=clamp(1.-rain*1.35,0.,1.)*(1.-wxLand.y)*smoothstep(.005,.18,wet);
   wet*=1.-.72*drying*(1.-basin);
   float film=basin*(1.-porous)*(1.-smoothstep(.01,.28,wxLand.x));
   vec3 sky=mix(vec3(.522,.671,.813),vec3(.759,.598,.477),dusk*.67);
   sky=mix(sky,vec3(.134,.191,.302),night);
   float shine=film*(.14+.65*f*f*f);
   if(rain>.002&&film>.015&&range<16.)
     shine+=rain*film*.267*walkRing(p.xz,range);
   c=c*(1.-wet*.34)+wet*sky*shine;
   c=mix(c,sky,film*film*wet*(.021+.101*f*f));
   // Break each warm reflection at the same dry edges as the sky wash.
   float streak=(.26+.74*basin)*(.49+.51*grain);
   c+=glow*wet*streak*(1.-porous)*(1.-smoothstep(.01,.24,wxLand.x));
 }
 if(wxLand.x>.002){
   float r=.63*broad+.37*grain;
   float lee=.5-.5*dot(n.xz,vec2(.886,.463));
   // A shallow lip holds snow on its sheltered side. Do not erase the
   // outline of a stone cap, or the trough and ridge of each footprint.
   float drift=(1.-up)*(.24*lee-.15)+.062*(walkCover-.8);
   float amount=1.12*wxLand.x+.52*r-.28+drift;
   float mask=smoothstep(.23,.65,amount)*up;
   if(mask>.001){
     float lum=dot(c,vec3(.26,.6,.14));
     vec3 shade=mix(vec3(.486,.614,.786),vec3(.907,.945,1.),smoothstep(.04,.68,lum));
     shade=mix(shade,shade*vec3(1.06,.93,.93),dusk);
     shade=mix(shade,vec3(.143,.191,.294)+lum*.69,night);
     float boot=wxPrint(p);
     vec3 snow=shade*(.862+.158*r)+c*.064;
     snow*=1.-boot*vec3(.436,.357,.253);
     snow*=1.-(1.-up)*(.258-.083*lee)*(1.-.41*wxLand.x);
     c=mix(c,snow,mask*.946);
   }
 }
 return mix(dry,c,walkCover);
}
vec3 walkGround(vec3 c,vec3 p,vec3 n,float night,float dusk){
 return walkGround(c,p,n,night,dusk,0.,vec3(0.));
}
#endif
`;
