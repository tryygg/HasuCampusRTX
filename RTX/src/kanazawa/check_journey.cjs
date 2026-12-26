// Test the actual browser collision code against compressed geometry, including stacked floors.
// node check_journey.cjs <path-to-assets/kanazawa> [scene ...]
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const root = process.argv[2];
const src = fs.readFileSync(path.join(root,'streets.js'),'utf8');
const surface = new Function(src.slice(src.indexOf('function inside('),src.indexOf('export function createWalk('))+'; return walkSurface;')();
if(!src.includes("floor:(x,z,feet)=>floorAt(x,z,feet)"))throw Error("Missing height-aware floor callback");
const checkpoints = {
 ice: [[9.27,7.22],[21,4.45],[26.78,4.45],[26.78,-6.82],[26.71,4.47],[29.48,4.47],[30.285,1.27]],
 library: [[4.372,4.79],[24.9,5.261],[27,6.4],[29.01,6.4],[29.01,-2.48],[25.54,-2.48]],
};
function read(key){
 const bytes = zlib.gunzipSync(fs.readFileSync(path.join(root,key+'.bin')));
 return JSON.parse(bytes.subarray(4,bytes.readUInt32LE(0)+4));
}
function go(floor,h,way,goal,name){
 let prev=way[0];
 for (const next of way){
  const dx=next[0]-prev[0],dz=next[1]-prev[1];
  const n=Math.max(1,Math.ceil(Math.hypot(dx,dz)/.027));
  for (let i=0;i<=n;i++){
   let x=prev[0]+dx*i/n,z=prev[1]+dz*i/n;
   let y=floor(x,z,h);
   if(y===null||Math.abs(y-h)>.26) throw Error(name+' blocked at '+[x,z,h].map(x=>x.toFixed(3))+' -> '+y);
   h=y;
  }
  prev=next;
 }
 if(goal!=null&&Math.abs(h-goal)>.09)throw Error(name+' floor '+h+' expected '+goal);
}
function connected(meta,floor,poses,key) {
 if(meta.layered||meta.curves?.length||Object.values(poses).some(p=>Math.abs(p[4]-meta.pose[4])>.25))return;
 const step=.119,coords=Object.values(poses);
 let xx=coords.map(p=>p[0]),zz=coords.map(p=>p[1]);
 const baseX=Math.min(...xx)-8, baseZ=Math.min(...zz)-8;
 const nx=Math.ceil((Math.max(...xx)+8-baseX)/step), nz=Math.ceil((Math.max(...zz)+8-baseZ)/step);
 const find=(x,z)=>Math.round((x-baseX)/step)+nx*Math.round((z-baseZ)/step);
 const state=new Int8Array(nx*nz), q=[find(...meta.pose)];
 if(floor(meta.pose[0],meta.pose[1],meta.pose[4])==null)return;
 state[q[0]]=1;
 let remains=Object.entries(poses);
 for(let i=0;i<q.length&&remains.length;i++){
   let from=q[i],ix=from%nx,iz=(from-ix)/nx;
   const tx=baseX+step*ix,tz=baseZ+step*iz;
   remains=remains.filter(([label,p])=>Math.hypot(p[0]-tx,p[1]-tz)>.186);
   for(const [a,b] of [[0,1],[1,0],[-1,0],[0,-1]]){
     let x=ix+a,z=iz+b,next=x+nx*z;
     if(x<0||x>=nx||z<0||z>=nz||state[next])continue;
     const px=tx+a*step,pz=tz+b*step,h=floor(px,pz,meta.pose[4]);
     if(h==null||Math.abs(h-meta.pose[4])>.25){state[next]=-1;continue;}
     if(floor((tx+px)*.5,(tz+pz)*.5,meta.pose[4])==null)continue;
     q.push(next);state[next]=1;
   }
 }
 if(remains.length)throw Error(key+" unreachable from spawn "+remains.map(a=>a[0]).join(","));
}
const scenes=process.argv.slice(3);
if(!scenes.length){
 for(const file of fs.readdirSync(root).filter(f=>f.endsWith('.bin'))){
  if(['district','grove','land','lookout','terrain','station','omicho','kazuemachi','higashi','kenrokuen'].includes(file.slice(0,-4)))continue;
  scenes.push(file.slice(0,-4));
 }
}
for(const key of scenes){
 const meta=read(key),floor=surface(meta);
 const poses={start:meta.pose,...meta.views}, d=meta.chunks.reduce((a,c)=>a+c[2]/3,0);
 function run(test){try{test()}catch(e){console.error(e.message);process.exitCode=1}}
 for(const [label,[x,z,yaw,pitch,h]] of Object.entries(poses)){
  run(()=>{
   if(![x,z,yaw,pitch,h].every(Number.isFinite))throw Error(key+' '+label+' incomplete pose');
   const a=floor(x,z,h);
   if(a===null||Math.abs(a-h)>.091) throw Error(key+' '+label+' invalid pose '+[x,z,h]+' -> '+a);
   if(!Array.from({length:32},(_,i)=>yaw+i*Math.PI/16).some(t=>{
    for(let j=1;j<=13;j++){
     const y=floor(x-j*.043*Math.sin(t),z-j*.043*Math.cos(t),a);
     if(y===null||Math.abs(y-a)>.9)return false;
    }return true;
   })) throw Error(key+' '+label+' cannot move');
  });
 }
 run(()=>connected(meta,floor,poses,key));
 if(checkpoints[key])run(()=>go(floor,meta.pose[4],checkpoints[key],key==='library'?11.055:null,key));
 for (const [i,route] of (meta.routes??[]).entries())run(()=>go(floor,route[0],route[1],route[2],key+'#'+i));
 if(key==='library'){
  const arc=Array.from({length:100},(_,i)=>[22.292*Math.sin(i*.01578),-22.292*Math.cos(i*.01578)]);
  const walk=[[0,0],[0,-20.99],[0,-21.096],[1.39,-21.096],[1.42,-22.146],...arc.slice(4),[24.84,0],[24.69,5.38],[0,5.38]];
  run(()=>go(floor,0,walk,7.425,key+' ground to bridge'));
  run(()=>go(floor,7.425,walk.slice().reverse(),0,key+' return to compass'));
 }
 console.log(key,d,'triangles,',Object.keys(poses).length,'views');
}
