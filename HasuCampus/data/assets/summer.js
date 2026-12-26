// Short-lived outdoor detail meshes. They participate in the normal depth test.
// None is a background layer, a collision object or an edit to the base campus.
const pi=Math.PI,tau=pi*2,{sin,cos,pow}=Math;
function seed(n){return ()=>((n=(Math.imul(1664525,n)+1013904223)>>>0)/4294967296)}
function build({Mesh,Geometry,Attr,Material,No,Ze},uniforms,name,mode){
 const p=[],rgb=[],params=[],faces=[];
 function sheet(m,n,fn){
  let start=p.length/3;
  for(let j=0;j<=n;j++)for(let i=0;i<=m;i++){
   const [x,y,z,col,A=0,B=0,C=0,L=1]=fn(i/m,j/n);
   p.push(x,y,z);params.push(A,B,C,L);rgb.push(...col);
   const k=start+i+j*(m+1);
   if(i&&j)faces.push(k-m-2,k-m-1,k,k-m-2,k,k-1)
  }
 }
 function rod(a,b,r,s,color,kind=0,id=0){
  const norm=x=>{let n=Math.hypot(...x);return x.map(j=>j/n)},diff=b.map((v,i)=>v-a[i]);
  const [x,y,z]=norm(diff),u=Math.abs(y)>.99?[1,0,0]:norm([-z,0,x]),v=[y*u[2]-z*u[1],z*u[0]-x*u[2],x*u[1]-y*u[0]];
  sheet(10,1,(f,t)=>{
   const size=r+(s-r)*t,g=f*tau;
   return [...a.map((k,i)=>k+diff[i]*t+(u[i]*cos(g)+v[i]*sin(g))*size),color,kind,id,0,.84+.16*sin(g)]
  });
 }
 function finish(){
  const g=new Geometry();
  for(const [key,data,n] of [['position',p,3],['pigment',rgb,3],['flow',params,4]])g.setAttribute(key,new Attr(new Float32Array(data),n));
  g.setIndex(faces);g.computeVertexNormals();
  const m=new Material({glslVersion:No,side:Ze,uniforms,defines:{POND:mode},
   vertexShader:`
    uniform vec4 wxWind,wxSeason,wxLand; uniform float dim;uniform vec3 light;
    in vec3 pigment;in vec4 flow;out vec3 c,n,wp;out vec4 v;
    void main(){
     vec3 p=position; c=pigment*flow.w;v=flow;
     float t=wxLand.w;
     #if POND==1
      float s=smoothstep(.02,.94,wxSeason.y);
      p.y=-19.4+(position.y+19.4)*s-.24*(1.-s);
      float lift=sin(dot(p.xz,vec2(1.65,.85))+1.47*t)*.012+.006*cos(p.x*3.2-p.z*.7+t);
      p.y+=lift;
      p.xz+=max(p.y+19.4,0.)*wxWind.xy*(.052+.046*sin(2.16*t+p.x+p.z));
      p.xz+=wxWind.xy*sin(t*1.1+p.z)*.016;
     #else
      if(flow.z>0.){
       float u=flow.x,j=flow.y,s=flow.z;
       float phase=dot(p.xz,vec2(.67,.87));
       float wind=sin(t*2.34+phase)+.37*sin(3.9*t+phase*1.84+u*5.);
       p.xz+=wxWind.xy*s*s*(.13+.14*wind);
       float ripple=sin(u*11.+t*3.4+phase+j*5.);
       p.z+=.038*ripple*s;
       p.y+=s*s*wxWind.z*(.026+.029*wind+.021*ripple);
      }
     #endif
     #ifdef CAST
      // Terrace and lake levels sampled from the original scene, metres.
      float level=POND==1?-19.391:-15.864;
      p.xz-=light.xz*max(.0,p.y-level)/max(.35,light.y);
      p.y=level;
     #endif
     wp=p;n=normal;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
    }`,
   fragmentShader:`in vec3 c,n,wp;in vec4 v;uniform float dim,golden;uniform vec3 light;out vec4 o;
    void main(){
     vec3 l=normalize(light);
     vec3 view=normalize(cameraPosition-wp);
     float d=abs(dot(l,n)),edge=1.-abs(dot(n,view));
     vec3 albedo=c;
     #if POND==1
      if(v.x==1.){
       float line=1.-smoothstep(.008,.043,abs(fract(v.y*17.-.013*sin(v.z*6.))-.5));
       albedo+=vec3(.13,.19,.052)*line*(1.-v.z)*.47;
      }
      if(v.x==2.)albedo+=vec3(.07,.055,.063)*pow(.5+.5*sin(v.y*38.),12.)*(1.-v.z);
     #else
      if(v.z>0.){
       float seam=smoothstep(.40,.494,max(abs(v.x-.5),abs(v.y-.5)));
       albedo*=1.-.075*seam;
       albedo*=.97+.03*sin(v.x*178.+sin(v.y*11.))*.72;
      }
     #endif
     vec3 col=albedo*(vec3(.69,.72,.815)+vec3(.46,.419,.309)*smoothstep(.10,.71,d));
     col+=edge*edge*albedo*.105;
     col*=.926;
     col*=mix(vec3(1.),vec3(1.18,.849,.698),golden);
     col*=mix(vec3(1.),vec3(.143,.176,.284),dim);
     o=vec4(col,1.);
    }`});
  const obj=new Mesh(g,m);obj.name=name;obj.userData.noShadow=true;
  // Use the deformed silhouette. No extra animation clock or static baked shadows.
  const shade=new Material({glslVersion:No,side:Ze,uniforms,defines:{POND:mode,CAST:1},
   depthWrite:false,transparent:true,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1,
   vertexShader:m.vertexShader,fragmentShader:`in vec4 v;uniform float dim;uniform vec4 wxAir,wxSeason;out vec4 o;
   void main(){
    float a=(1.-.83*dim)*(1.-.56*wxAir.y-.78*wxAir.z-.67*wxAir.w);
    #if POND==1
     if(v.x<.999||v.x>1.001||cameraPosition.y< -19.4)discard;
     o=vec4(.009,.098,.131,.32*a*smoothstep(.17,.94,wxSeason.y));
    #else
     if(cameraPosition.y< -15.87)discard;
     o=vec4(.062,.084,.194,.158*a);
    #endif
   }`});
  const shadow=new Mesh(g,shade);
  shadow.name=name+' / Shade';shadow.userData.noShadow=true;shadow.frustumCulled=false;
  obj.add(shadow);return obj;
 }
 return {sheet,rod,finish}
}
export function lotusBeds(D,U){
 const {sheet,rod,finish}=build(D,U,'Lotus / July',1),rnd=seed(4141);
 for(const [cx,cz,count]of[[-187.24,-94.9,33],[-181.48,-95.4,27],[-188.77,-91.4,22],[-194.16,-88.1,34],[-190.8,-95.8,19],[-177.51,-92.52,31],[-202,-88.4,32],[-180,-101,19],[-192.4,-103,18]]){
  const taken=[];
  for(let i=0;i<count;i++){
   const u=tau*rnd(),q=Math.sqrt(rnd()),x=cx+2.03*q*cos(u),z=cz+1.236*q*sin(u),y=-19.355+pow(rnd(),4)*.183;
   const r=.137+.206*rnd(),a=rnd()*tau,tilt=rnd()*.169;
   if(taken.some(([X,Z,R])=>Math.hypot(x-X,z-Z)<.78*(r+R)))continue;
   taken.push([x,z,r]);
   const leaf=[.17+.11*rnd(),.45+.16*rnd(),.147+.128*rnd()];
   sheet(42,5,(s,t)=>{
    const f=s*(tau-.29)+a,g=t*r*(1+.063*sin(f*4.)+.039*cos(f*7.)),wave=sin(7.*f+.41)*.024+sin(15.*f)*.009;
    return [x+cos(f)*g,y+(.038+wave)*t*t+g*tilt*sin(f),z+sin(f)*g,leaf,1,s,t,.72+.29*t+.07*sin(f*31)]
   });
   if(y>-19.32)rod([x,-19.45,z],[x,y+.015,z],.008,.006,[.17,.32,.082]);
   if(i%5!==0&&rnd()>.075)continue;
   const by=y+.16+.23*rnd(),bx=x+.14*cos(a),bz=z+.14*sin(a),scale=.89+.36*rnd(),bud=rnd()<.24;
   rod([x,-19.46,z],[bx,by+.014,bz],.009,.005,[.325,.503,.147]);
   for(let layer=0;layer<3;layer++){
    const num=9-layer*2;
    for(let j=0;j<num;j++){
     const f=tau*j/num+.427*layer+rnd()*.13,wide=scale*(.047-layer*.0075),opening=bud?.022:scale*(.138-layer*.041)*(.86+.22*rnd());
     sheet(6,8,(s,t)=>{
      const w=wide*(2*s-1)*Math.sin(Math.PI*Math.pow(t,.93))**.77;
      const dist=(.013+opening*pow(t,1.4)+.006*layer)*(1-.2*(s-.5)**2);
      const h=by+.008*layer+(.056+.022*layer+(bud?.041:0))*Math.sin(1.6*t)+.015*(t**4)+w*w*7;
      const edge=2*Math.abs(s-.5),k=Math.min(.97,t*t*.89+edge*.155);
      const pigment=[1.04,.94-.673*k,.921-.328*k];
      return [bx+dist*cos(f)-sin(f)*w,h,bz+dist*sin(f)+cos(f)*w,pigment,2,s,t,.88+.18*t];
     });
    }
   }
   if(!bud){
    for(let i=0;i<26;i++){
     const f=tau*i/26;
     rod([bx,by+.018,bz],[bx+.032*cos(f),by+.069+.016*rnd(),bz+.032*sin(f)],.002,.003,[1.,.738,.169])
    }
    rod([bx,by,bz],[bx,by+.079,bz],.011,.018,[.891,.71,.206]);
   }
  }
 }
 return finish();
}

export function linen(D,U){
 const {sheet,rod,finish}=build(D,U,'Laundry on the dormitory terrace',0);
 const pos=(x,h,z=0)=>[ -346.395+.919145*(x-18.41)+.393919*(z-7.83),-15.870+h,237.068-.393919*(x-18.41)+.919145*(z-7.83)];
 const steel=[.648,.676,.754],teal=[.086,.356,.412];
 const bar=(a,b,r,col=steel)=>rod(pos(...a),pos(...b),r,r,col);
 for(const x of [-1.55,1.55]){
   for(const s of [-1,1]){
    bar([x,0,s*.49],[x,1.77,-s*.068],.023);
    bar([x-.12,.023,s*.485],[x+.12,.023,s*.485],.033,teal);
   }
   bar([x-.018,1.34],[x+.021,1.34],.046,teal)
 }
 bar([-1.78,1.708],[1.78,1.708],.027);
 for(let a of [-1,1])bar([a*1.7,1.708],[a*1.81,1.708],.029,teal);
 for(const [i,x,w,h,color,accent] of [
   [0,-1.02,.808,1.208,[.949,.973,.98],[.722,.802,.935]],
   [1,-.303,.41,.738,[.929,.678,.752],[.987,.931,.964]],
   [2,.164,.367,.681,[.582,.83,.795],[.931,.978,.955]],
   [3,.936,.913,1.266,[.994,.974,.872],[.931,.729,.547]]
 ]){
   for(const side of [-1,1]){
    const H=h*(side===1?1:.874);
    sheet(32,26,(u,t)=>{
     const fold=.015*sin(u*22+i)+.007*sin(u*38.-t*2)+.012*cos(t*4+u*8);
     const s=t<.109?Math.sin(t/.109*pi*.5):1;
     const shade=.93+.074*sin(u*22+i);
     const pp=pos(x+(u-.5)*w,1.745-t*H+.01*sin(6*u+i)*t,(.033+fold*t)*s*side+.026*t*sin(u*15+i+.9*t));
     const band=(t>.77&&t<.84||t>.874&&t<.91);
     return [...pp,band?accent:color,u,t,t,shade];
    })
   }
   for(let s of [-1,1]){
    const a=x+s*w*.368;
    bar([a,1.657,.046],[a,1.824,-.036],.014,accent);bar([a,1.657,-.046],[a,1.824,.036],.014,accent);
    bar([a-.021,1.754],[a+.021,1.754],.019);
   }
 }
 return finish()
}
