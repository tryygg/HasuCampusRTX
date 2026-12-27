// Boundaries and heights follow the walk, in metres. Room tone and footsteps
// share the same listener but not the same volume control.
const ramp=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
const tiled=new Set(["hirai","maki","yuzen","teraoka","murakami","hachiban","ootsuka"]);
const teahouses=[[-32.435,-.22,30.4,-27.455,2.74,40.84],[-2.9,-.22,58.74,4.56,2.74,74.8]];

export function soundMap(id,meta,wood,covered){
 const rooms=id==="higashi"?teahouses:meta.interiors??[];
 const shops=[];
 // The two market shops sit in a covered street, one above a different
 // stretch of the ground floor. Use their own rotated bounds, not the
 // broad light volumes which span several floors of the arcade.
 for(const [name,[x,y,z,a]] of Object.entries(meta.shopOrigins??{})){
  const b=meta.wood?.find(b=>Math.hypot(b[0]-x,b[1]-z)<.01);
  if(b)shops.push([x,y,z,Math.cos(a),Math.sin(a),b[2]/2,b[3]/2,name==="hirai"?3.055:3.37]);
 }
 const arcade=id==="omicho";
 function roomAt(x,y,z){
  let room=0,hall=0;
  if(arcade){
   hall=covered(x,z,y-1.47)?.8:0;
   for(const [ox,oy,oz,c,s,w,d,h] of shops){
    const u=x-ox,v=z-oz;
    const gap=Math.min(w-Math.abs(c*u-s*v),d-Math.abs(s*u+c*v),y-oy,oy+h-y);
    room=Math.max(room,ramp((gap+.37)/1.53));
   }
   hall*=1-room*.93;
  }else{
   for(const [x0,y0,z0,x1,y1,z1] of rooms){
    const gap=Math.min(x-x0,x1-x,z-z0,z1-z,y-y0,y1-y);
    const weight=ramp((gap+.35)/1.47);
    if(y1-y0>4.07||Math.min(x1-x0,z1-z0)>15)hall=Math.max(hall,weight);
    else room=Math.max(room,weight);
   }
   if(id==="station"&&covered(x,z,y-1.47))hall=.72;
   hall*=1-room;
  }
  return {room,hall};
 }
 function surface(x,z,y=1.5){
  if(id==="masuho"&&x< -59.4)return 227;
  if(id==="kenrokuen")return Math.abs(z)>.77?48:40;
  if(arcade)return roomAt(x,y,z).room>.35?56:40;
  if(wood(x,z))return tiled.has(id)?56:64;
  if(id==="masuho"&&((x> -57&&x< -45)||(x>3.63&&x<7.1)))return 48;
  return rooms.length&&roomAt(x,y,z).room>.55?56:40;
 }
 // The older riverside, coastal and garden exports use "water" anchors.
 const sound={...meta.sounds,surface,roomAt};
 if(sound.water&&!sound.shore&&!sound.stream)sound[id==="masuho"?"shore":"stream"]=sound.water;
 return sound;
}

// Accumulate the clay trail sections directly from the imported path and
// its two extensions. Only the upper and lower edges of each strip survive.
export function lookoutSound(){
 const bins=new Map();
 function add(key,z){
  const edge=bins.get(key);
  if(edge){edge[0]=Math.min(edge[0],z);edge[1]=Math.max(edge[1],z)}
  else bins.set(key,[z,z]);
 }
 function path(vertices,indices){
  for(let i=0;i<vertices.length;i+=3)add(Math.round(vertices[i]*8),vertices[i+2]);
  // The hand-built continuation is coarser than the imported strip.
  // Rasterise both borders so a step between its vertices still lands on clay.
  if(indices)for(let i=0;i<indices.length;i+=3)for(let j=0;j<3;j++){
   const a=indices[i+j]*3,b=indices[i+(j+1)%3]*3;
   const x0=vertices[a]*8,x1=vertices[b]*8,z0=vertices[a+2],z1=vertices[b+2];
   for(let n=Math.ceil(Math.min(x0,x1));n<=Math.max(x0,x1)&&x0!==x1;n++)
    add(n,z0+(z1-z0)*(n-x0)/(x1-x0));
  }
 }
 function surface(x,z){
  const edge=bins.get(Math.round(x*8));
  return edge&&z>=edge[0]-.04&&z<=edge[1]+.04?40:48;
 }
 return {path,sounds:{tree:[[-6,4,3],[7,3,-5],[-9.1,4,9.4],[3.6,3.8,9.89]],surface}};
}
