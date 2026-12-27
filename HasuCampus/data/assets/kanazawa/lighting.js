// A source has a finite radius, a painted tint (possibly above 1), and an
// optional linear emission. Outdoor lamps and the Kanazawa renderer share
// one view-aware shortlist. Only recompute when the eye moves appreciably.
const linear=x=>x<=.04045?x/12.92:Math.pow((x+.055)/1.055,2.4);
export function makeLightRig(data,limit=20){
 const sources=data.map((v,id)=>{
  const [x,y,z,r,red,green,blue,intensity]=v;
  const peak=Math.max(.0001,red,green,blue);
  const rgb=intensity===undefined?[linear(red/peak),linear(green/peak),linear(blue/peak)]:[red,green,blue];
  const power=intensity??peak;
  const energy=power*(.2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2]);
  const radius=Math.max(.1,r);
  return {id,x,y,z,r:radius,rgb,power,paint:v,energy,keep:0,score:0,
   range:Math.max(85,radius*3.6+35),weight:Math.pow(energy,.71)};
 });
 // Alternate lists, keeping the last selection intact for the hysteresis pass.
 const last=new Float64Array(6);
 let valid=false,selected=[],scratch=[],revision=0;
 return {count:sources.length,get revision(){return revision;},choose(eye,dir){
  if(valid&&Math.abs(eye.x-last[0])+Math.abs(eye.y-last[1])+Math.abs(eye.z-last[2])<.39&&
     dir.x*last[3]+dir.y*last[4]+dir.z*last[5]>.9992)return selected;
  valid=true;
  last[0]=eye.x;last[1]=eye.y;last[2]=eye.z;
  last[3]=dir.x;last[4]=dir.y;last[5]=dir.z;
  const next=scratch;next.length=0;
  for(const l of sources){
   const dx=l.x-eye.x,dy=l.y-eye.y,dz=l.z-eye.z;
   const d=Math.sqrt(dx*dx+dy*dy+dz*dz+.0025);
   if(d>l.range||l.energy<.001)continue;
   const front=(dx*dir.x+dy*dir.y+dz*dir.z)/d;
   // A nearby lamp behind the camera can still light the wall in front.
   const visible=Math.min(1,Math.max(0,(front-.26)*1.5+l.r/(d+.9)));
   const span=Math.max(.1,d-.27*l.r);
   const weight=(.135+.865*visible*visible)*l.weight;
   l.score=weight*(1+l.keep)/(1+span*span/(l.r*l.r+.34));
   if(next.length===limit&&next[limit-1].score>=l.score)continue;
   let n=next.length;
   while(n>0&&next[n-1].score<l.score)n--;
   for(let i=Math.min(limit-1,next.length);i>n;i--)next[i]=next[i-1];
   next[n]=l;
  }
  for(const l of selected)l.keep=0;
  // Preserve both the first sixteen ray candidates and the raster tail.
  for(let i=0;i<next.length;i++)next[i].keep=i<16?.16:.07;
  scratch=selected;selected=next;revision++;return selected;
 }};
}
