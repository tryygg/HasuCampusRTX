// Find the exact triangles of the signlamp() and bed() assemblies after AO,
// seam reconciliation and chunking. Nothing is modelled by the runtime.
// node RTX/src/kanazawa/bake_fittings.mjs HasuCampus/data/assets/kanazawa
import {readFileSync,writeFileSync} from "node:fs";
import {join,resolve} from "node:path";
import {pathToFileURL} from "node:url";
import {gzipSync} from "node:zlib";
import assert from "node:assert/strict";
const dir=resolve(process.argv[2]),output=resolve(process.argv[3]||dir);
const {processAsset}=await import(pathToFileURL(join(dir,"jobs.js")));
function fit({meta,chunks,packs}){
 const market=meta.key==="omicho",items=[],cells=new Map();
 const fish=new Set(["真鯛","あじ","のどぐろ","寒ぶり","加能がに","ほたて","やりいか","貝"]);
 const key=(x,z)=>Math.floor(x*2)+4096*Math.floor(z*2);
 for(const ch of chunks){
  if(ch.group!=="print")continue;
  const {position:p,normal:n,uv,ink}=packs[ch.pack].attrs;
  assert.equal(p.length%12,0);
  for(let i=0,j=0;i<p.length;i+=12,j+=4){
   if(ink[4*j+3]!==15)continue;
   const w=Math.hypot(p[i+3]-p[i],p[i+4]-p[i+1],p[i+5]-p[i+2]);
   const h=Math.hypot(p[i+6]-p[i],p[i+7]-p[i+1],p[i+8]-p[i+2]);
   const u=uv[2*j]*4096,v=uv[2*j+1]*4096;
   const caption=meta.signs.find(([a,b,x,y])=>u>=a-.5&&u<=a+x+.5&&v>=b-.5&&v<=b+y+.5);
   if(!caption)continue;
   if(market){
    if(Math.abs(w-.173*.932)>.004||Math.abs(h-.106*.93)>.004||Math.abs(n[i+1]-19)>1)continue;
   }else if(w<.138||w>.147||Math.abs(h-.157*[...caption[4]].length)>.005||
             p[i+1]<1.4||p[i+1]>2.35||Math.abs(n[i+1])>1)continue;
   const tall=market?.106:caption[4]==="志摩"?.526:.642;
   const depth=market?.016:caption[4]==="志摩"?.120:.118;
   const nx=n[i]/127,ny=n[i+1]/127,nz=n[i+2]/127;
   const x=(p[i]+p[i+9])*.5-depth*nx,y=(p[i+1]+p[i+10])*.5-depth*ny-(market?.001:0);
   const z=(p[i+2]+p[i+11])*.5-depth*nz;
   if(!market&&items.some(q=>Math.hypot(x-q.x,y-q.y,z-q.z)<.013))continue;
   const item={x,y,z,nx,nz,tall,id:items.length,cold:fish.has(caption[4]),shell:0,letters:0};
   items.push(item);
   for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){
    const k=key(x,z)+a*4096+b;
    if(!cells.has(k))cells.set(k,[]);cells.get(k).push(item);
   }
  }
 }
 const parts=[];
 for(let i=0;i<chunks.length;i++){
  const ch=chunks[i],print=ch.group==="print";
  if(!print&&ch.group!=="solid")continue;
  const {index,attrs:{position:p,ink}}=packs[ch.pack];
  const ranges=[];
  for(let j=0;j<index.length;j+=3){
   const a=index[j],k=ink[a*4+3];
   if(!print&&(market?k!==60:k!==9&&k!==1))continue;
   const y=p[3*a+1];
   if(market?(y<.911||y>1.29):(y<1.51||y>2.37))continue;
   const near=cells.get(key(p[3*a],p[3*a+2]));if(!near)continue;
   assemblies:for(const q of near){
    for(let m=0;m<3;m++){
     const v=3*index[j+m],dx=p[v]-q.x,dy=p[v+1]-q.y,dz=p[v+2]-q.z;
     if(market){
      const along=dx*q.nx+dz*q.nz;
      if(Math.abs(q.nz*dx-q.nx*dz)>.091||Math.abs(.989*dy-.1515*along)>.057||
         Math.abs(along+.15*dy)>.0205)continue assemblies;
     }else if(Math.abs(dx)>.136||Math.abs(dz)>.136||Math.abs(dy)>q.tall*.5+.034)continue assemblies;
    }
    if(print)q.letters++;else q.shell++;
    const last=ranges.at(-1);
    if(last&&last[2]===q.id&&last[0]+last[1]===j)last[1]+=3;
    else ranges.push([j,3,q.id]);
    break;
   }
  }
  if(ranges.length)parts.push([i,ranges]);
 }
 const counts={};for(const item of items){
  const id=item.shell+"/"+item.letters;counts[id]=1+(counts[id]||0);
 }
 console.log(meta.key,items.length,"assemblies",counts);
 assert.ok(items.length);
 for(const q of items){
  assert.equal(q.letters,market?2:8);
  assert.ok(market?q.shell===12:q.shell===132,JSON.stringify(q));
 }
 const round=x=>Math.round(x*1e5)/1e5;
 const trays=[],pivots=[];
 for(const q of items){
  const {x,y,z,nx,nz,id}=q;
  // The lower edge sits on a stake. The lantern hangs below its bracket.
  pivots.push([x,y+(market?-.044:q.tall*.5+.041),z,(market?-1:1)*(.5+((id*73)%131)/131)].map(round));
  if(q.cold){
   const a=nx/Math.hypot(nx,nz),b=nz/Math.hypot(nx,nz);
   trays.push([x-.153*b-.255*a,y-.049,z+.153*a-.255*b,a,b].map(round));
  }
 }
 return {parts,pivots,trays};
}
for(const id of ["higashi","omicho"]){
 const bytes=readFileSync(join(dir,id+".bin"));
 const packet=await processAsset({kind:"walk",id,batch:false,compressed:Uint8Array.from(bytes).buffer});
 const fitted=fit(packet);
 const payload={version:1,id,source:bytes.readUInt32LE(bytes.length-8),...fitted};
 const data=gzipSync(JSON.stringify(payload),{level:9});
 console.log("attachment size",data.length,"cold trays",fitted.trays.length);
 writeFileSync(join(output,id+"-attachments.bin"),data);
}
