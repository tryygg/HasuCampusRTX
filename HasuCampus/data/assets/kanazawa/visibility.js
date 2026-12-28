// Conservative tile bounds for the water seen by the primary camera.
// A river can stretch behind several districts. Keep a tight box per stretch.
export function waterBounds(){
 const tiles=new Map();
 const rect=new Float64Array(4),planes=new Float64Array(24);
 // Clip the contributing faces of a tile in WORLD space, including edges
 // crossing the near plane. Projecting only the visible corners can drop
 // the entire river when the camera is on a bridge. Reuse scratch storage.
 const vertices=new Float64Array(48),scratch=new Float64Array(48);
 let full=false;
 function face(b,indices,m,pad){
  let a=vertices,c=scratch,n=12;
  for(let j=0;j<4;j++){
   const k=(indices>>>(j*4))&7;
   a[j*3]=b[k&1?3:0];a[j*3+1]=k&2?b[4]+pad:b[1]-pad;a[j*3+2]=b[k&4?5:2];
  }
  for(let i=0;i<24;i+=4){
   const u=planes[i],v=planes[i+1],w=planes[i+2],d=planes[i+3];
   let prev=n-3,dist=u*a[prev]+v*a[prev+1]+w*a[prev+2]+d,end=0;
   for(let j=0;j<n;j+=3){
    const x=a[j],y=a[j+1],z=a[j+2],next=u*x+v*y+w*z+d;
    if((dist<0)!==(next<0)){
     const t=dist/(dist-next);
     c[end++]=a[prev]+t*(x-a[prev]);c[end++]=a[prev+1]+t*(y-a[prev+1]);c[end++]=a[prev+2]+t*(z-a[prev+2]);
    }
    if(next>=0){c[end++]=x;c[end++]=y;c[end++]=z;}
    prev=j;dist=next;
   }
   if(!end)return;
   const tmp=c;c=a;a=tmp;n=end;
  }
  for(let j=0;j<n;j+=3){
   const x=a[j],y=a[j+1],z=a[j+2];
   const d=m[3]*x+m[7]*y+m[11]*z+m[15];
   if(!(d>.001)){full=true;return;}
   const u=.5+.5*(m[0]*x+m[4]*y+m[8]*z+m[12])/d;
   const v=.5+.5*(m[1]*x+m[5]*y+m[9]*z+m[13])/d;
   rect[0]=Math.min(rect[0],u);rect[1]=Math.min(rect[1],v);
   rect[2]=Math.max(rect[2],u);rect[3]=Math.max(rect[3],v);
  }
 }
 return {
  triangle(ax,ay,az,bx,by,bz,cx,cy,cz){
   const key=Math.floor((ax+bx+cx)/36)+","+Math.floor((az+bz+cz)/36);
   let b=tiles.get(key);
   if(!b){b=[ax,ay,az,ax,ay,az];tiles.set(key,b);}
   b[0]=Math.min(b[0],ax,bx,cx);b[3]=Math.max(b[3],ax,bx,cx);
   b[1]=Math.min(b[1],ay,by,cy);b[4]=Math.max(b[4],ay,by,cy);
   b[2]=Math.min(b[2],az,bz,cz);b[5]=Math.max(b[5],az,bz,cz);
  },
  mesh(g){
   const v=g.attributes.position.array,idx=g.index?.array;
   for(let i=0,n=idx?.length??v.length/3;i<n-2;i+=3){
    const a=3*(idx?idx[i]:i),b=3*(idx?idx[i+1]:i+1),c=3*(idx?idx[i+2]:i+2);
    this.triangle(v[a],v[a+1],v[a+2],v[b],v[b+1],v[b+2],v[c],v[c+1],v[c+2]);
   }
  },
  // UV bounds of visible water in the slightly wider reflected projection.
  // Two horizontal faces, then the four sides for a displaced surface.
  footprint(primary,reflected,pad=0){
   const m=primary.elements;
   for(let i=0,j=0;i<3;i++)for(let sign=-1;sign<=1;sign+=2){
    for(let q=0;q<16;q+=4)planes[j++]=m[q+3]+sign*m[q+i];
    planes[j-1]+=.0008;
   }
   rect[0]=rect[1]=Infinity;rect[2]=rect[3]=-Infinity;full=false;
   const r=reflected.elements;
   for(const b of tiles.values()){
    face(b,0x4510,r,pad);
    if(pad||b[1]!==b[4]){
     face(b,0x6732,r,pad);face(b,0x2310,r,pad);face(b,0x6754,r,pad);
     face(b,0x2640,r,pad);face(b,0x3751,r,pad);
    }
    if(full)return null;
   }
   return rect[2]>=rect[0]&&rect[3]>=rect[1]?rect:null;
  },
  // Clip-space AABB test with a small margin for wave movement and jitter.
  visible(matrix,eye,range=Infinity){
   const m=matrix.elements;
   tiles:for(const b of tiles.values()){
    if(eye&&Math.hypot(Math.max(0,b[0]-eye.x,eye.x-b[3]),Math.max(0,b[2]-eye.z,eye.z-b[5]))>range)continue;
    for(let i=0;i<3;i++)for(let sign=-1;sign<=1;sign+=2){
     const x=m[3]+sign*m[i],y=m[7]+sign*m[4+i],z=m[11]+sign*m[8+i];
     if(m[15]+sign*m[12+i]+x*b[x<0?0:3]+y*b[y<0?1:4]+z*b[z<0?2:5]<-.28*(Math.abs(x)+Math.abs(y)+Math.abs(z)))continue tiles;
    }
    return true;
   }
   return false;
  }
 };
}
