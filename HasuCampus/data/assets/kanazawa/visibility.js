// Conservative tile bounds for the water seen by the primary camera.
// A river can stretch behind several districts. Keep a tight box per stretch.
export function waterBounds(){
 const tiles=new Map();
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
