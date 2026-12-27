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
vec3 walkGround(vec3 c,vec3 p,vec3 n,float night,float dusk){
 if(n.y<.09||wxLand.x+wxLand.y<.001)return c;
 vec2 uv=(p.xz-walkCell.xy)*vec2(walkCell.z,-walkCell.z)+.5;
 float edge=max(abs(uv.x-.5),abs(uv.y-.5));
 if(walkCell.w<.5||edge>.497)return wxGround(c,p,n,night,dusk);

 // The middle sample protects narrow eaves. The four neighbours soften
 // the line between the dry threshold and rain blowing in from the street.
 vec2 dx=vec2(1./768.,0.);
 float centre=openAbove(uv,p.y);
 float sideA=openAbove(uv+dx,p.y)+openAbove(uv-dx,p.y);
 float sideB=openAbove(uv+dx.yx,p.y)+openAbove(uv-dx.yx,p.y);
 float reach=centre*.52+.12*(sideA+sideB);
 float fade=1.-smoothstep(.31,.488,edge);
 walkCover=mix(1.,reach,fade);
 if(walkCover<.001)return c;

 float loose=wxNoise(p.xz*.816+vec2(22.,13.));
 float edgeWater=wxNoise(p.xz*3.7+.41*loose);
 float basin=smoothstep(.31,.78,loose*.72+edgeWater*.28);
 float clearing=clamp(1.-wxAir.z*1.35,0.,1.);
 float soil=clamp(wxLand.y*1.09,0.,1.);
 // Low spots stay dark after the exposed high stone starts drying.
 float drying=clearing*(1.-soil)*smoothstep(.005,.18,soil);
 float retain=1.-.72*drying*(1.-basin);
 // Snow collects on broad ledges and in the lee. Preserve the drawn
 // brush colour of the stone lip instead of whitening the whole lantern.
 float slope=smoothstep(.29,.89,n.y);
 float lee=.5-.5*dot(n.xz,vec2(.886,.463));
 float lip=clamp((1.-slope)*.29+(1.-lee)*.11+.07*(.5-edgeWater),0.,.38);
 float cap=1.-lip*(1.-.53*wxLand.x);
 float ground=mix(retain,cap,clamp(wxLand.x*3.,0.,1.));
 float amount=walkCover*mix(1.,ground,fade);
 vec3 damp=wxGround(c,p,n,night,dusk);
 // One painted strip of reflected sky in the deepest patches. Keep it
 // broad and quiet, including during a fast pan or under a low night sky.
 float film=basin*basin*soil*slope*(1.-smoothstep(.01,.26,wxLand.x));
 float grazing=1.-abs(dot(normalize(cameraPosition-p),n));
 vec3 skyTint=mix(vec3(.59,.68,.73),vec3(.78,.581,.422),dusk);
 skyTint=mix(skyTint,vec3(.112,.161,.24),night);
 damp=mix(damp,skyTint,film*fade*(.021+.103*grazing*grazing));
 return mix(c,damp,amount);
}
`;
