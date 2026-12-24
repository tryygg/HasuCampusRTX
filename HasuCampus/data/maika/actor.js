export async function addMaika({scene,cam,height,refresh,Group,Mesh,Material,Geo,Attr,Texture,Plane}){
 const model=await (await fetch('maika/model.json')).json(),root=new Group(),maps={},moves=[];
 const x=-3.92,z=60.15;
 root.position.set(x,height(x,z)??0,z);root.rotation.y=.265;root.name='Maika_Winter';root.scale.x=-1;
 await Promise.all(['cos','hair','eye','eye_highlightmain','face','skin'].map(async key=>{
  const im=new Image();im.src='maika/'+key+'.png';await im.decode();
  const tex=new Texture(im);tex.colorSpace='srgb';tex.wrapS=tex.wrapT=1000;tex.anisotropy=4;tex.needsUpdate=true;maps[key]=tex;
 }));
 for(const d of model){
  const g=new Geo(),p=new Attr(new Float32Array(d.xyz),3);
  g.setAttribute('position',p);g.setAttribute('uv',new Attr(new Float32Array(d.uv),2));g.setIndex(d.tris.flat());
  let offset=0;
  const mats=d.tris.map((arr,i)=>{
   g.addGroup(offset,arr.length,i);offset+=arr.length;
   const key=({Hair_Long:'hair',Eye:i?'eye':'eye_highlightmain',Face:'face',Brow:'face',Skin:'skin'})[d.name]||'cos';
   const mat=new Material({map:maps[key],side:2,toneMapped:false});
   if(key==="face"||key==="skin")mat.color.setRGB(.94,.86,.84);
   if(key==='eye_highlightmain'){mat.transparent=true;mat.blending=2;mat.depthWrite=false}
   return mat
  });
  const mesh=new Mesh(g,mats);mesh.name=d.name;if(['Face','Brow','Eye'].includes(d.name))g.sourceFace=d;root.add(mesh);
  if(Object.keys(d.blend).length)moves.push({p,d});
 }
 const cv=document.createElement('canvas');cv.width=cv.height=128;const ctx=cv.getContext('2d'),gr=ctx.createRadialGradient(64,64,1,64,64,64);
 gr.addColorStop(0,'rgba(60,39,53,.46)');gr.addColorStop(.55,'rgba(46,39,55,.23)');gr.addColorStop(1,'rgba(34,35,46,0)');ctx.fillStyle=gr;ctx.fillRect(0,0,128,128);
 let shadowMap=new Texture(cv);shadowMap.needsUpdate=true;
 let shadow=new Mesh(new Plane(.72,.47),new Material({map:shadowMap,transparent:true,depthWrite:false,side:2}));
 shadow.rotation.x=-Math.PI/2;shadow.position.set(0,.027,.035);root.add(shadow);
 scene.add(root);
 let last='',blinkAt=performance.now()+3000,sm=0,prev=performance.now();
 function update(t){
  const dist=Math.hypot(cam.position.x-x,cam.position.z-z);
  if(dist>22)return;
  const dt=Math.min(.1,(t-prev)/1000);prev=t;
  const target=dist<3.25?1:0;
  sm+=Math.sign(target-sm)*Math.min(Math.abs(target-sm),dt*3.4);
  const elapsed=t-blinkAt;
  const blink=Math.max(0,Math.min(1,elapsed/85,(225-elapsed)/115));
  if(elapsed>225)blinkAt=t+2500+Math.random()*3000;
  const sig=sm.toFixed(3)+'/'+blink.toFixed(3);if(sig===last)return;last=sig;
  for(const {p,d} of moves){
   p.array.set(d.xyz);
   for(const [state,w] of [['normal', (1-sm)*(1-blink)],['normal-blink',(1-sm)*blink],['smile',sm*(1-blink)],['smile-blink',sm*blink]]){
    if(w)for(const [i,a,b,c] of d.blend[state]||[]){p.array[3*i]+=a*w;p.array[3*i+1]+=b*w;p.array[3*i+2]+=c*w}
   }
   p.needsUpdate=true
  }
  refresh()
 }
 update(performance.now());return {update,root}
}
