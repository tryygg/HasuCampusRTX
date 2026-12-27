// Distances, sources and listener vectors are in the active Three.js world (metres).
// One shared context. Buffers can be decoded during a map transfer without starting
// a second copy. A far source fades out before another anchor takes over.
const clamp=x=>Math.max(0,Math.min(1,x));
const busLevel=(id,n)=>clamp((Number(document.getElementById(id)?.value??localStorage[id]??n)||0)/100);
// Early wall reflections and a soft diffuse tail. The two short, seeded
// stereo impulses are created once per audio context. No microphone, extra
// recording, or second context is needed to cross a doorway.
function response(ctx,hall){
 const rate=ctx.sampleRate,seconds=hall?.96:.33;
 const b=ctx.createBuffer(2,Math.ceil(rate*seconds),rate);
 let seed=hall?37823:8507;
 for(let ch=0;ch<2;ch++){
  const samples=b.getChannelData(ch);
  const taps=hall?[.021,.036,.061,.082]:[.006,.012,.019,.028];
  for(let i=0;i<taps.length;i++){
   const wall=taps[i]+((ch+i)%2?.0011:0);
   samples[Math.round(wall*rate)]=(i===2?-1:1)*(.56-.084*i);
  }
  let h=0,sum=0;
  const first=Math.floor(rate*taps[1]);
  for(let i=0;i<samples.length;i++){
   if(i>=first){
    seed=(Math.imul(1664525,seed)+1013904223)>>>0;
    h+=.38*(seed/2147483648-1-h);
    samples[i]+=h*.155*Math.sqrt(16000/samples.length)*Math.exp(-7.1*(i-first)/samples.length);
   }
   sum+=samples[i]*samples[i];
  }
  const norm=1/Math.sqrt(sum);
  for(let i=0;i<samples.length;i++)samples[i]*=norm;
 }
 return b;
}
export function makeSoundscape({context,climate,campus,X,Nt}){
 let ctx,mix,lowpass,steps,live=false,started=false,foot=0,next=0,previous,table,points;
 const clips=new Map(),channels=new Map(),dir=new X(),up=new X(),mat=new Nt(),eye=new X();
 let local,space,place,foley=40,moisture=0;
 const impulses=[];
 function releaseSpace(){
  if(!space)return;
  for(const [filter,echo,returnGain] of space){
   steps.disconnect(filter);local.disconnect(filter);
   filter.disconnect();echo.disconnect();returnGain.disconnect();
  }
  space=null;
 }
 function blendSpace(room,hall,pause){
  if(pause||!table?.roomAt){releaseSpace();return}
  if(!space){
   if(room+hall<.01||!ctx.createConvolver)return;
   space=[0,1].map(i=>{
    const filter=ctx.createBiquadFilter(),echo=ctx.createConvolver(),returnGain=ctx.createGain();
    echo.normalize=false;echo.buffer=impulses[i]??=response(ctx,i);
    filter.type='lowpass';filter.frequency.value=i?3750:5350;filter.Q.value=-1;
    returnGain.gain.value=0;
    steps.connect(filter);local.connect(filter);
    filter.connect(echo).connect(returnGain).connect(ctx.destination);
    return [filter,echo,returnGain];
   });
  }
  glide(space[0][2].gain,.165*room,.109);
  glide(space[1][2].gain,.205*hall,.162);
 }
 const fallback=[[-9,4,9],[10,5,22],[-8,4,39],[-10,4,60],[12,3,-40],[-190,-12,-68],[-205,-9,-27],[-365,-9,236]];
 function survey(){
   const tree=[],shore=[],stream=[];
   const p=new X();
   campus.updateMatrixWorld(true);
   campus.traverse(m=>{
     if(!m.isMesh)return;
     const a=m.geometry.attributes;
     if(m.name==='trunk'&&m.isInstancedMesh&&m.material.defines?.LOD===0){
       for(let i=0;i<m.count;i++){
         m.getMatrixAt(i,mat);p.setFromMatrixPosition(mat).applyMatrix4(m.matrixWorld);
         if(p.y>-48&&p.y<55)tree.push([p.x,p.y+3.64,p.z]);
       }
     }
     if(!a.tone||!['water','water-stream','pond-garden','dorm-pool'].includes(m.name))return;
     const g=m.geometry,idx=g.index?.array,draw=g.drawRange;
     const end=Math.min(draw.start+draw.count,idx?idx.length:a.position.count);
     for(let i=draw.start;i<end;i+=3){
       const j=idx?idx[i]:i,k=Math.round(a.tone.getW(j));
       if(k!==11&&k!==19)continue;
       p.fromBufferAttribute(a.position,j).applyMatrix4(m.matrixWorld);
       if(p.y>-55)(k===11?shore:stream).push(p.toArray());
     }
   });
   function bin(all,d){const cells=new Map();for(const p of all)cells.set(Math.round(p[0]/d)+','+Math.round(p[2]/d),p);return [...cells.values()]}
   return {tree:bin(tree.length?tree:fallback,5.4),shore:bin(shore,4),stream:bin(stream,4),
      transit:[[51,1,32],[-356,-14,214]],shop:[[-55,-6,15],[-60,-7,70]]};
 }
 function init(){
   if(started)return;
   if(!window.AudioContext)return;
   ctx=context();started=true;
   mix=ctx.createGain();mix.gain.value=0;
   lowpass=ctx.createBiquadFilter();lowpass.type='lowpass';lowpass.Q.value=-.42;lowpass.frequency.value=15100;
   mix.connect(lowpass).connect(ctx.destination);steps=ctx.createGain();steps.connect(ctx.destination);
   local=ctx.createGain();local.gain.value=0;local.connect(ctx.destination);
   for(const name of ['wind','bushwarbler','suzumushi','semi','stream','shop','transit','shallows','shower','drips','step0','step1','step2','step3','step4','step5']){
     fetch(new URL('./ambience/'+name+'.ogg',import.meta.url)).then(r=>{
       if(!r.ok)throw Error(name+' '+r.status);return r.arrayBuffer()
     }).then(b=>ctx.decodeAudioData(b)).then(b=>clips.set(name,b)).catch(err=>console.warn('Field recording',name,err));
   }
 }
 function resume(){
   try{
     init();if(ctx?.state==='suspended')ctx.resume().catch(()=>{});
     if(ctx){steps.gain.value=1;live=true}
   }catch(e){console.warn('Audio context',e)}
 }
 for(const event of ['pointerdown','keydown','touchstart'])window.addEventListener(event,()=>{if(!live||ctx?.state!=='running')resume()},{capture:true,passive:true});
 function quiet(){
   if(!ctx)return;
   mix.gain.cancelScheduledValues(ctx.currentTime);
   local.gain.cancelScheduledValues(ctx.currentTime);local.gain.value=0;
   mix.gain.value=0;steps.gain.value=0;releaseSpace();live=false;
 }
 document.addEventListener('visibilitychange',()=>{if(document.hidden)quiet();else if(started)resume()});
 window.addEventListener('pagehide',quiet);
 window.addEventListener('pageshow',()=>{if(started&&!document.hidden)resume()});
 function glide(param,x,k=.08){if(Number.isFinite(x))param.setTargetAtTime(x,ctx.currentTime,k)}
 function layer(key,name,height,pos,rate=1){
   const t=ctx.currentTime;
   let a=channels.get(key);
   if(height<.0009||!clips.has(name)){
     if(a&&!a.sleep){
       a.sleep=true;glide(a.volume.gain,0,.101);
       a.timer=setTimeout(()=>{
         if(a.sleep&&channels.get(key)===a){a.source.stop();a.source.disconnect();a.panner?.disconnect();a.volume.disconnect();channels.delete(key)}
       },950);
     }return;
   }
   if(!a){
     const source=ctx.createBufferSource(),volume=ctx.createGain();
     source.buffer=clips.get(name);source.loop=true;volume.gain.value=0;
     source.playbackRate.value=rate;
     let panner;
     if(pos){
       panner=ctx.createPanner();panner.panningModel='HRTF';panner.distanceModel='inverse';
       panner.refDistance=1;panner.rolloffFactor=0;
       panner.positionX.value=pos[0];panner.positionY.value=pos[1];panner.positionZ.value=pos[2];
       source.connect(panner).connect(volume);
     }else source.connect(volume);
     const bus=key==='shop'&&table?.roomAt?local:mix;
     volume.connect(bus);
     source.start(t,(t*rate+source.buffer.duration*(.1+Math.random()*.75))%source.buffer.duration);
     channels.set(key,a={source,volume,panner,bus});
   }
   if(key==='shop'&&a.bus!==(table?.roomAt?local:mix)){
     a.volume.disconnect();a.bus=table?.roomAt?local:mix;a.volume.connect(a.bus);
   }
   if(a.sleep){clearTimeout(a.timer);a.sleep=false}
   if(pos&&a.panner){
     glide(a.panner.positionX,pos[0],.04);glide(a.panner.positionY,pos[1],.04);glide(a.panner.positionZ,pos[2],.04)
   }
   glide(a.volume.gain,height,.145)
 }
 function distance(p){return Math.hypot(eye.x-p[0],eye.y-p[1],eye.z-p[2])}
 const anchors={};
 function source(key,name,sites,height,range,rate){
   if(!sites?.length||height<.001){layer(key,name,0);return}
   let near=Infinity,spot;
   for(const p of sites){let d=distance(p);if(d<near){near=d;spot=p}}
   let old=anchors[key];
   if(old&&distance(old)<near*1.16+.92)spot=old;
   else anchors[key]=spot;
   const d=distance(spot);
   const fade=clamp((range-d)/(.67*range));
   layer(key,name,height*fade*fade/(1+(d/(.48*range))**2),spot,rate);
 }
 function step(snow,run,original,feet){
   if(!live||document.hidden)return false;
   const name=snow?'step'+((foot++*5+Math.floor(Math.random()*2))%6):null;
   const b=clips.get(name);
   if(!b){
     if(!original)originalFoot(run,feet);
     return false;
   }
   const source=ctx.createBufferSource(),gain=ctx.createGain();
   gain.gain.value=busLevel('stepLevel',46)*(.53+.18*run);
   source.buffer=b;source.playbackRate.value=.91+Math.random()*.13+.08*run;
   source.connect(gain).connect(steps);source.onended=()=>{source.disconnect();gain.disconnect()};source.start();
   return true
 }
 function readyStep(i){
   const id='tile'+i;
   if(clips.has(id))return;
   clips.set(id,null);
   fetch('shoe/'+i+'.wav').then(r=>r.arrayBuffer()).then(b=>ctx.decodeAudioData(b)).then(b=>clips.set(id,b)).catch(()=>clips.delete(id));
 }
 function ground(feet){
   return table?.surface?.(feet?.x??eye.x,feet?.z??eye.z,feet?feet.y+1.5:eye.y)??40;
 }
 function originalFoot(run,feet){
   const site=foley=ground(feet);
   const i=site+(foot++%5),id='tile'+i;
   if(!clips.has(id))readyStep(i);
   const b=clips.get(id);if(!b)return;
   const a=ctx.createBufferSource(),g=ctx.createGain();
   g.gain.value=busLevel('stepLevel',46)*(.44+.17*run);a.buffer=b;a.playbackRate.value=.975+.1*run+Math.random()*.05;
   a.connect(g).connect(steps);a.onended=()=>{a.disconnect();g.disconnect()};a.start();
   const drops=clips.get('drips');
   if(moisture>.09&&drops&&site===40&&g.gain.value){
    // Small heel splash. Vary the portion of the local rain recording.
    const rush=ctx.createBufferSource(),gain=ctx.createGain(),t=ctx.currentTime+.012;
    rush.buffer=drops;rush.playbackRate.value=1.16+.19*run;
    gain.gain.setValueAtTime(0,t);
    gain.gain.linearRampToValueAtTime(g.gain.value*.36*moisture,t+.009);
    gain.gain.exponentialRampToValueAtTime(.00001,t+.155);
    rush.connect(gain).connect(steps);
    rush.onended=()=>{rush.disconnect();gain.disconnect()};
    rush.start(t,Math.random()*Math.max(0,drops.duration-.31),.237);
   }
 }
 function tick(view){
   if(!ctx||!live||document.hidden||ctx.state!=='running')return;
   const {camera,world,indoor,room,away,dusk,night,dawn,roof,edge,pause}=view;
   let t=performance.now();
   const zone=indoor?room:world.uuid;
   if(previous===zone&&t<next)return;
   next=t+60;
   if(previous!==zone){
      for(const key of Object.keys(anchors))delete anchors[key];
      previous=zone;
      releaseSpace();moisture=0;
      if(away)for(const base of [40,48,56,64,227])for(let i=0;i<5;i++)readyStep(base+i);
      if(!points)points=survey();
      table=indoor?{}:away?(world.userData.sounds??{tree:[[-6,4,3],[7,3,-5]]}):points;
      mix.gain.cancelScheduledValues(ctx.currentTime);mix.gain.value=0;
      local.gain.cancelScheduledValues(ctx.currentTime);local.gain.value=0;
      for(const [key,a] of channels){a.volume.gain.cancelScheduledValues(ctx.currentTime);a.volume.gain.value=0}
   }
   const listener=ctx.listener;
   camera.getWorldPosition(eye);camera.getWorldDirection(dir);up.set(0,1,0).transformDirection(camera.matrixWorld);
   for(const [key,v] of [['position',eye],['forward',dir],['up',up]]){
     glide(listener[key+'X'],v.x,.023);glide(listener[key+'Y'],v.y,.023);glide(listener[key+'Z'],v.z,.023);
   }
   const {wxSeason:s,wxAir:a,wxLand:g}=climate.uniforms;
   const [spring,summer,fall,winter]=s.value,[,,rain,snow]=a.value,clock=g.value[3];
   const bright=1-night,open=(1-rain*.91)*(1-snow*.78);
   const breeze=.81+.19*Math.sin(clock*.53+eye.z*.023)+.06*Math.sin(clock*1.46);
   const m=pause?0:busLevel('natureLevel',44);
   place=table?.roomAt?.(eye.x,eye.y,eye.z);
   const shop=place?.room??0,hall=place?.hall??0;
   const enclosure=clamp(shop+.52*hall);
   moisture=away&&!roof?clamp(g.value[1])*(1-enclosure):0;
   foley=ground(view.body);
   blendSpace(shop,hall,pause);
   glide(local.gain,m*(1-.09*shop),m===0?.013:.16);
   glide(mix.gain,m*(indoor?.32:1),m===0?.013:.16);
   const cutoff=roof?7800:16000;
   glide(lowpass.frequency,indoor?1560:cutoff+(2080-cutoff)*enclosure,.135);
   layer('air','wind',(.23+.21*rain+.105*snow)*breeze*(.92-.23*night)*(1-.69*enclosure));
   layer('rain','shower',rain*(roof?.52:1.04)*(1-.67*enclosure));
   layer('birds','bushwarbler',indoor?(.19+.28*spring)*bright*open:0);
   layer('insects','suzumushi',indoor?.17*night*(summer+fall):0);
   layer('indoorRain','drips',indoor?rain*.8:0);
   source('gutter','drips',edge?[edge]:null,rain*1.27*(1-.75*enclosure),10,.96);
   const grove=table.tree,volume=(table.wild??1)*(1-.8*enclosure);
   source('chiff','bushwarbler',grove,(.25+.26*dawn+.18*spring-.12*summer)*open*bright*(1-.78*winter)*volume,36,.968);
   source('cicada','semi',grove,.435*summer*open*bright*(1-.6*dusk)*volume,29,1);
   source('cricket','suzumushi',grove,.27*(summer+.82*fall+.18*spring)*open*(night+.38*dusk)*volume,42,.95);
   source('bank','shallows',table.shore,.86-.21*winter,25,1.016);
   source('brook','stream',table.stream,.38+.086*rain,21,.93);
   source('traffic','transit',table.transit,(.4-.18*night)*(1-.72*enclosure),66,1);
   source('shop','shop',table.shop,.55*bright*(1-.28*dusk),17,.986)
 }
 return {tick,step,resume,info:()=>({state:ctx?.state,files:clips.size,channels:[...channels].filter(([k,v])=>!v.sleep).map(([k])=>k),level:mix?.gain.value,cutoff:lowpass?.frequency.value,
  surface:foley,moisture,room:place?.room??0,hall:place?.hall??0,returns:space?.map(v=>v[2].gain.value)??[]})}
}
