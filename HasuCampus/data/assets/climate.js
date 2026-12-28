import {outdoorUniforms,outdoorShader} from "./outdoors.js";
// Shared between the campus, open-air stage and Kanazawa. No network or location services.
const clamp=(v,lo=0,hi=1)=>Math.max(lo,Math.min(hi,v));
const mix=(x,y,a)=>x+(y-x)*a;
const seasons=["spring","summer","autumn","winter"];
const skies=["auto","sun","cloud","mist","rain","snow"];
const storeKey="hasu.weather.v1";
const load=()=>{try{return JSON.parse(localStorage.getItem(storeKey))||{}}catch{return {}}};
const saved=load();
const prefs={
 season:seasons.includes(saved.season)?saved.season:"spring",
 sky:skies.includes(saved.sky)?saved.sky:"auto",
 strength:Number.isFinite(saved.strength)?clamp(saved.strength,.2,1):.8,
 cycle:saved.cycle===true
};
const patterns=[
 ["sun","cloud","rain","sun","mist","sun"],
 ["sun","rain","cloud","sun","rain","sun"],
 ["sun","mist","sun","cloud","rain","sun"],
 ["snow","cloud","snow","sun","mist","snow"]
];
const climateData={
 sun:[0,0,0,0],cloud:[.72,.08,0,0],mist:[.64,.96,0,0],
 rain:[.96,.28,1,0],snow:[.877,.247,0,1]
};
const uni=x=>({value:x}),vec=()=>new Float32Array(4);
const greenery=vec(),air=vec(),ground=vec();
const uniforms={...outdoorUniforms,wxSeason:uni(greenery),wxAir:uni(air),wxLand:uni(ground)};
let elapsed=0,age=0,period=0,loss=null,repaint=()=>{},updateUI=()=>{},last=0,viewState=()=>({});
const nowSeason=()=>seasons.indexOf(prefs.season);
const actual=()=>prefs.sky==="auto"?patterns[nowSeason()][Math.floor(period/110)%6]:prefs.sky;
const defoliate=()=>loss??[0,0,Math.min(.86,.12+age/133),1][nowSeason()];
function persist(){try{localStorage.setItem(storeKey,JSON.stringify(prefs))}catch{}}
function choose(k,v){
 if(k==="season"&&seasons.includes(v)){prefs.season=v;age=0;period=0;loss=null}
 else if(k==="sky"&&skies.includes(v)){prefs.sky=v;period=0}
 else if(k==="cycle")prefs.cycle=!!v;
 else if(k==="strength")prefs.strength=clamp(Number(v),.2,1);
 else if(k==="loss")loss=v==null?null:clamp(Number(v));
 else return;
 persist();updateUI();repaint();
}
let second=-1;
function advance(dt,instant=false){
 const before=actual();
 elapsed+=dt;age+=dt;period+=dt;
 if(prefs.cycle&&age>=180){
  const steps=Math.floor(age/180);age%=180;period=age;loss=null;
  prefs.season=seasons[(nowSeason()+steps)%4];persist();
 }
 const target=actual(),s=nowSeason(),amount=prefs.strength;
 const step=instant?1:1-Math.exp(-dt*1.34);
 for(let i=0;i<4;i++){
  const b=climateData[target][i]*(i<2?.55+amount*.54:amount);
  air[i]=mix(air[i],b,step);
  greenery[i]=mix(greenery[i],+(i===s),step);
  if(Math.abs(b-air[i])<.0005)air[i]=b;
  if(Math.abs(+(s===i)-greenery[i])<.0005)greenery[i]=+(s===i);
 }
 // Snow can settle, melt in rain and leave the ground wet after the sky clears.
 const winter=s===3;
 const pack=target==="snow"?1:winter?(target==="rain"?.11:.42):0;
 const melting=ground[0]>pack;
 const rate=melting?(target==="rain"?.21:winter?.024:.17):.102*(.2+amount);
 ground[0]=mix(ground[0],pack,instant?(winter?.46:0):1-Math.exp(-dt*rate));
 if(ground[0]<.002&&pack===0)ground[0]=0;
 ground[1]=mix(ground[1],Math.max(air[2],melting?ground[0]*.49:0),instant?.52:1-Math.exp(-dt*(air[2]>.01?.79:.125)));
 ground[2]=mix(ground[2],defoliate(),step);ground[3]=elapsed%86400;
 if(before!==target||Math.floor(elapsed)!==second){second=Math.floor(elapsed);updateUI()}
}
advance(0,true);
function tick(t){
 const dt=last?clamp((t-last)*.001,0,.5):0;last=t;
 advance(dt);
 return air[2]+air[3]>.001||greenery[2]>.001||greenery[0]>.001||ground[1]>.001||Math.abs(ground[2]-defoliate())>.001||greenery[nowSeason()]<.999||Math.abs(air[0]-climateData[actual()][0]*(.55+prefs.strength*.54))>.001||ground[0]>.001||prefs.cycle;
}
const state=()=>({...prefs,weather:actual(),age:+age.toFixed(1),leavesLost:+ground[2].toFixed(2),snowCover:+ground[0].toFixed(3),wetness:+ground[1].toFixed(2),...viewState()});
function initUI({invalidate,reader,language}){
 repaint=invalidate;viewState=reader;
 makePanel(language);
 window.render_game_to_text=()=>JSON.stringify(state());
 window.advanceTime=ms=>{if(!Number.isFinite(ms)||ms<=0)return;advance(ms*.001);last=performance.now();repaint()};
}
export const climate={uniforms,initUI,choose,tick,state,advance,connect};

const marks={
 spring:'<g fill="#f18ba7" stroke="#f18ba7" stroke-width="1">'+[0,72,144,216,288].map(d=>'<path transform="rotate('+d+' 16 16)" d="M16 16Q5 7 13 3L16 6L19 3Q27 7 16 16"/>').join("")+'</g><circle cx="16" cy="16" r="3" fill="#ffed98" stroke="none"/>',
 summer:'<path fill="#60b890" stroke="#60b890" d="M26 4C24 10 31 24 16 26C3 29 1 13 13 10Q23 8 26 4Z"/><path stroke="white" d="M6 27L20 14M12 21L12 16M13 20L19 20"/>',
 autumn:'<path fill="#ed9251" stroke="#ed9251" d="M16 27L6 24L10 21L2 14L10 15L8 7L14 11L16 2L19 12L25 7L22 16L30 14L22 22L26 24Z"/><path d="M16 30V14M16 22L10 18M16 22L22 18"/>',
 winter:'<g stroke="#70afe0">'+[0,60,120,180,240,300].map(d=>'<path transform="rotate('+d+' 16 16)" d="M16 16V3M12 6L16 10L20 6"/>').join("")+'</g>',
 auto:'<path d="M26 11A11 11 0 0 0 6 12M5 5V12H12M6 21A11 11 0 0 0 26 20M27 27V20H20"/>',
 sun:'<circle cx="16" cy="16" r="6" fill="#ffbd54" stroke="#f5a635"/><path d="M16 2V5M16 27V30M2 16H5M27 16H30M6 6L8 8M24 24L26 26M6 26L8 24M24 8L26 6" stroke="#f5a635"/>',
 cloud:'<path fill="#96b7cc" stroke="#96b7cc" d="M8 24C0 24 0 13 8 13C8 3 24 3 24 13C32 13 32 24 24 24Z"/>',
 mist:'<path d="M4 9H19M23 9H28M8 16H28M4 23H10M14 23H24" stroke="#8ca8ac" stroke-width="3"/>',
 rain:'<path fill="#739dbc" stroke="#739dbc" d="M8 18C1 18 1 10 9 10C10 1 23 1 24 10C31 10 31 18 24 18Z"/><path d="M10 22L7 27M17 22L14 29M24 22L21 27" stroke="#6cadda"/>'
};
marks.snow=marks.winter;
function icon(name){return '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+marks[name]+'</svg>'}
const titles={
 zh:['四季与天气','春','夏','秋','冬','随季节','晴天','多云','薄雾','下雨','下雪','强度','落叶','四季轮换','每季 3 分钟','积雪','跟随','天气'],
 tw:['四季與天氣','春','夏','秋','冬','隨季節','晴天','多雲','薄霧','下雨','下雪','強度','落葉','四季輪換','每季 3 分鐘','積雪','跟隨','天氣'],
 ja:['季節と天気','春','夏','秋','冬','おまかせ','晴れ','曇り','霧','雨','雪','強さ','落葉','季節の移ろい','各季節 3 分','積雪','自動','天気'],
 en:['Seasons & weather','Spring','Summer','Autumn','Winter','Auto','Sun','Clouds','Mist','Rain','Snow','Intensity','Leaf fall','Cycle seasons','3 min each','Snow cover','Auto','Weather']
};
function makePanel(language){
 const dock=document.createElement("div");dock.id="hasu-seasons";
 const safe=document.querySelector("#safe");safe.append(dock);
 dock.innerHTML=`<style>
 @font-face{font-family:"Weather Round CN";src:url("${new URL("./kanazawa/weather-zh.woff2",import.meta.url)}") format("woff2");font-weight:200 900;font-display:swap}
 @font-face{font-family:"Weather Round TW";src:url("${new URL("./kanazawa/weather-tw.woff2",import.meta.url)}") format("woff2");font-weight:200 900;font-display:swap}
 @font-face{font-family:"Weather Round JP";src:url("${new URL("./kanazawa/weather-ja.woff2",import.meta.url)}") format("woff2");font-weight:200 900;font-display:swap}
 #hasu-seasons[data-language=zh]{font-family:"Weather Round CN",var(--font)}
 #hasu-seasons[data-language=tw]{font-family:"Weather Round TW",var(--font)}
 #hasu-seasons[data-language=ja]{font-family:"Weather Round JP",var(--font)}
 #hasu-seasons button,#hasu-seasons output{font-family:inherit}
 .full #hasu-seasons,.hide #hasu-seasons,.pop #hasu-seasons,#hasu-seasons [hidden]{display:none}
 #hasu-seasons{--map-bottom:calc(var(--edge) + 124px * var(--u) + 14px + var(--ic));position:absolute;left:calc(var(--edge) + (124px * var(--u) - var(--ic)) / 2);top:var(--map-bottom);pointer-events:none;z-index:6}
 #hasu-seasons button,#hasu-seasons section{pointer-events:auto}
 #hasu-seasons .tool{display:grid;place-items:center}
 #hasu-seasons .tool svg{width:92%;height:92%;filter:drop-shadow(1px 0 white) drop-shadow(-1px 0 white) drop-shadow(0 2px white) drop-shadow(0 -2px white) drop-shadow(0 2px 3px #28413769)}
 #hasu-seasons .tool em{top:50%;left:calc(100% + 5px);right:auto;transform:translate(0,-50%);line-height:1.5}
 #hasu-seasons .tool[aria-expanded=true] em{opacity:0}
 #wxPanel{position:absolute;left:calc(var(--ic) + 10px);top:calc(-1 * var(--ic) - 5px);width:min(335px,100vw - var(--edge) * 2 - var(--ic) - 12px - 36px);padding:17px 18px;overflow:auto;max-height:calc(var(--vh) - var(--edge)*2 - 124px*var(--u) - 14px);overscroll-behavior:contain;line-height:1.45;color-scheme:light;font-size:14px;touch-action:pan-y;cursor:default;box-sizing:border-box}
 #hud[data-mood=night] #wxPanel{color-scheme:dark}
 #wxPanel header,#wxPanel footer,#wxPanel label,#wxPanel .wxStat{display:flex;align-items:center;gap:8px}
 #wxPanel header{font-weight:800;font-size:19px;justify-content:space-between;margin:0 0 12px}
 #wxPanel header button{display:grid;place-items:center;color:#ea7a9d;background:var(--paper2);border-radius:50%;width:29px;height:29px;flex:none}
 #wxPanel .wxGrid button span{white-space:nowrap;line-height:1.47;letter-spacing:0}
 #wxPanel .wxGrid svg{flex:none}
 #wxPanel .wxGrid{display:grid;gap:6px;grid-template-columns:repeat(4,minmax(0,1fr));margin:0 0 10px}
 #wxPanel .wxSkies{grid-template-columns:repeat(3,minmax(0,1fr))}
 #wxPanel .wxGrid button{border-radius:13px;background:var(--paper2);color:var(--ink);font-size:13px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;padding:7px 1px;border:2px solid transparent;font-weight:700;transition:background .22s,border-color .22s}
 #wxPanel .wxGrid button:hover{border-color:var(--line)}
 #wxPanel .wxGrid button[aria-pressed=true]{background:var(--petal,#fff0f5);border-color:#ef8eae;color:var(--pick)}
 #wxPanel .wxGrid svg{width:28px;height:28px}
 #wxPanel .wxSkies button{flex-direction:row;gap:5px;font-size:13px;padding:9px 1px}
 #wxPanel .wxSkies svg{width:19px;height:19px}
 #wxPanel label{margin:9px 0;font-size:13px;color:var(--ink2);font-weight:600}
 #wxPanel input[type=range]{flex:auto;min-width:32px;width:0;accent-color:#e8799a;cursor:pointer;touch-action:none}
 #wxPanel output{min-width:38px;text-align:right;font-variant-numeric:tabular-nums;color:var(--ink)}
 #wxPanel footer{margin-top:12px;border-top:1px solid var(--line);padding-top:3px;justify-content:space-between}
 #wxPanel input[type=checkbox]{accent-color:#e5799a;width:18px;height:18px;cursor:pointer}
 #wxPanel small,#wxPanel .wxStat{font-size:12px;color:var(--ink2)}
 #wxPanel .wxStat{justify-content:space-between;margin-bottom:6px}
 #wxPanel .wxStat b{font-weight:700;color:var(--ink)}
 #wxPanel #wxFollow{border-radius:10px;padding:3px 6px;font-size:11px;color:var(--pick);background:var(--petal,#fff0f5)}
 @media(max-height:660px){#wxPanel{top:calc(var(--edge) - var(--map-bottom));max-height:calc(var(--vh) - 2 * var(--edge))}}
 @media(max-width:490px){
  #hasu-seasons .tool[aria-expanded=true]{visibility:hidden}
  #wxPanel{position:fixed;inset:50% auto auto 50%;transform:translate(-50%,-50%);width:min(92vw,330px);max-height:88vh;padding:14px}
 }
 @media(max-width:335px){#wxPanel .wxSkies button{flex-direction:column;gap:2px;padding:5px 0}#wxPanel .wxGrid button{font-size:12px}#wxPanel header{font-size:17px}}
 </style>
 <button type="button" class="tool" id="wxButton" aria-controls="wxPanel" aria-expanded="false"><span style="display:contents"></span><em class="st"></em></button>
 <section id="wxPanel" class="paper" hidden>
 <header><span></span><button id="wxClose" type="button" aria-label="Close"><svg width="17" height="17" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M4 4L14 14 M4 14L14 4"/></svg></button></header>
 <div class="wxGrid wxSeasons"></div><div class="wxStat"><b></b><span></span></div><div class="wxGrid wxSkies"></div>
 <label><span></span><input type="range" id="wxStrength" min="20" max="100" step="1"><output></output></label>
 <label><span></span><input type="range" id="wxLoss" min="0" max="100" step="1"><output></output><button id="wxFollow"></button></label>
 <footer><label><input type="checkbox" id="wxCycle"><span></span></label><small></small></footer>
 </section>`;
 const get=s=>dock.querySelector(s),panel=get("section"),button=get("#wxButton");
 const buttons=new Map();
 for(const [group,items,selector] of [["season",seasons,".wxSeasons"],["sky",skies,".wxSkies"]]){
  for(const item of items){
   const b=document.createElement("button");b.type="button";b.dataset.wx=item;b.innerHTML=icon(item)+"<span></span>";
   b.onclick=()=>choose(group,item);get(selector).append(b);buttons.set(item,b);
  }
 }
 let lang=null,stamp="";
 updateUI=()=>{
  const l=language(),t=titles[l]||titles.zh;
  if(l!==lang){
   lang=l;dock.dataset.language=l;
   dock.lang=({zh:"zh-Hans",tw:"zh-Hant",ja:"ja",en:"en"})[l]||"zh-Hans";
   get("#wxClose").setAttribute("aria-label",({zh:"关闭",tw:"關閉",ja:"閉じる",en:"Close"})[l]||"Close");
   get("header span").textContent=t[0];button.querySelector("em").textContent=t[0]+"　B";
   button.setAttribute("aria-label",t[0]);panel.setAttribute("aria-label",t[0]);
   let i=1;for(const b of buttons.values())b.lastChild.textContent=t[i++];
   get("#wxStrength").previousSibling.textContent=t[11];get("#wxLoss").previousSibling.textContent=t[12];
   get("footer span").textContent=t[13];get("footer small").textContent=t[14];get("#wxFollow").textContent=t[16];
  }
  if(stamp!==prefs.season){get("#wxButton span").innerHTML=icon(prefs.season);stamp=prefs.season}
  if(panel.hidden)return;
  for(const [name,b] of buttons)b.setAttribute("aria-pressed",String(name===prefs.season||name===prefs.sky));
  const pct=x=>Math.round(100*x)+"%";
  get(".wxStat b").textContent=t[17]+" · "+t[5+skies.indexOf(actual())];
  get(".wxStat span").textContent=ground[0]>.01?t[15]+" "+pct(ground[0]):"";
  const intensity=get("#wxStrength"),drop=get("#wxLoss");
  intensity.value=Math.round(prefs.strength*100);intensity.nextSibling.textContent=pct(prefs.strength);
  intensity.parentElement.hidden=actual()==="sun";
  drop.value=Math.round(defoliate()*100);drop.nextSibling.textContent=pct(defoliate());
  drop.parentElement.hidden=nowSeason()<2;get("#wxFollow").hidden=loss===null;
  get("#wxCycle").checked=prefs.cycle;
 };
 function open(value){
  if(value)document.querySelector('#note[aria-expanded=true]')?.click();
  panel.hidden=!value;button.setAttribute("aria-expanded",String(value));
  if(!value&&dock.contains(document.activeElement))document.activeElement.blur();
  if(value)updateUI();
 }
 button.onclick=()=>open(panel.hidden);get("#wxClose").onclick=()=>open(false);
 get("#wxStrength").oninput=e=>choose("strength",+e.target.value/100);
 get("#wxLoss").oninput=e=>choose("loss",+e.target.value/100);
 get("#wxFollow").onclick=e=>{e.preventDefault();choose("loss",null)};
 get("#wxCycle").onchange=e=>choose("cycle",e.target.checked);
 for(const ev of ["pointerdown","pointerup","click","wheel"])dock.addEventListener(ev,e=>e.stopPropagation());
 document.addEventListener("pointerdown",e=>{if(!e.composedPath().includes(dock))open(false)},true);
 window.addEventListener("keydown",e=>{
  if(e.code==="Escape"&&!panel.hidden){e.stopImmediatePropagation();e.preventDefault();open(false);return}
  if(e.code==="KeyB"&&!e.repeat&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&button.getClientRects().length){
   e.stopImmediatePropagation();e.preventDefault();open(panel.hidden);return;
  }
  if(!panel.hidden&&/^(KeyT|KeyP|KeyF|KeyH|KeyC|KeyG)$/.test(e.code))open(false);
  if(e.composedPath().includes(dock)&&/^(Arrow|Space|Enter|Home|End)/.test(e.code))e.stopPropagation();
 },true);
 updateUI();
}

// Colour operations are performed before the outdoor renderers' tone mapping.
export const weatherShader=`
${outdoorShader}
uniform vec4 wxSeason,wxAir,wxLand;
float wxRandom(vec2 p){
 vec3 q=fract(p.xyx*vec3(.1031,.11369,.13787));
 q+=dot(q,q.yzx+19.19);return fract((q.x+q.y)*q.z);
}
float wxNoise(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(wxRandom(i),wxRandom(i+vec2(1.,0.)),f.x),mix(wxRandom(i+vec2(0.,1.)),wxRandom(i+1.),f.x),f.y);
}
vec3 wxSky(vec3 c,vec3 dir,float night,float dusk){
 if(wxAir.x<.001)return c;
 float y=max(.02,dir.y);
 vec2 q=dir.xz/(y+.16)*1.1+vec2(wxLand.w*.012,0.);
 float f=wxNoise(q)*.61+wxNoise(q*2.47)*.27+wxNoise(q*5.13)*.12;
 vec3 cloud=mix(vec3(.52,.646,.78),vec3(.90,.926,.972),f);
 cloud=mix(cloud,vec3(.85,.664,.624),dusk*.4);
 cloud*=1.-.44*wxAir.z-.29*smoothstep(.08,.6,y);
 cloud=mix(cloud,vec3(.048,.074,.143)*(.66+f),night);
 return mix(c,cloud,min(.988,wxAir.x*(.91+.29*f)));
}
vec3 wxAerial(vec3 c,vec3 p,float night,float dusk,float scale){
 if(wxAir.x<.001)return c;
 float r=length(p-cameraPosition);
 float fac=1.-exp(-r*scale*(.001*wxAir.x+.026*wxAir.y+.003*wxAir.z));
 vec3 airColour=mix(vec3(.719,.81,.887),vec3(.858,.737,.707),dusk*.45);
 airColour=mix(airColour*(1.-.35*wxAir.z-.166*wxAir.w),vec3(.066,.092,.155),night);
 vec3 diffuse=mix(c,vec3(dot(c,vec3(.28,.59,.13))),.18*wxAir.x);
 diffuse*=mix(vec3(1.),vec3(.77,.844,.96),wxAir.x*(1.-night*.55));
 return mix(diffuse,airColour,min(.985,fac));
}
vec3 wxLeaf(vec3 c,vec3 p,float up,float night,float cherry,float evergreen){
 float seed=wxNoise(p.xz*.179+vec2(.29,.033)*p.y);
 float flecks=wxNoise(p.xz*1.11+p.y*.73);
 float value=dot(c,vec3(.31,.57,.12));
 float t=smoothstep(.16,.84,.71*seed+.29*flecks);
 vec3 summer=mix(vec3(.43,.98,.4),vec3(.93,1.29,.392),t);
 summer*=value*mix(1.08,.68,cherry);
 vec3 fall=mix(vec3(1.29,.116,.065),vec3(1.80,.573,.062),smoothstep(.12,.63,t));
 fall=mix(fall,vec3(1.71,1.238,.196),smoothstep(.50,.82,t));
 fall*=max(.012,value)*mix(1.38,.87,cherry);
 vec3 leaf=c;
 leaf=mix(leaf,summer,wxSeason.y*mix(.41,1.,cherry));
 leaf=mix(leaf,fall,wxSeason.z*mix(.97,.09,evergreen));
 vec3 bark=vec3(.575,.452,.40)*value;
 vec3 winter=mix(bark,c*vec3(.52,.67,.72),evergreen);
 leaf=mix(leaf,winter,wxSeason.w);
 if(wxLand.x>.002){
  float cap=smoothstep(.18,.8,wxLand.x*1.04+.35*up+.52*flecks-.28);
  vec3 frost=mix(vec3(.767,.848,.972),vec3(.104,.141,.222),night);
  leaf=mix(leaf,frost*(.74+.29*seed+.24*up)+value*.25,cap*.93);
 }
 return leaf;
}
vec3 wxGrass(vec3 c){
 float lum=dot(c,vec3(.32,.57,.11));
 c=mix(c,c*vec3(.79,1.025,.88),wxSeason.y);
 c=mix(c,vec3(1.34,1.028,.395)*lum,.78*wxSeason.z);
 return mix(c,vec3(.89,.762,.615)*lum,wxSeason.w*.86);
}
vec3 wxGround(vec3 c,vec3 p,vec3 n,float night,float dusk){
 if(n.y<.09||wxLand.x+wxLand.y<.001)return c;
 float up=smoothstep(.22,.87,n.y);
 float broad=wxNoise(p.xz*.89+p.y*1.2),grain=wxNoise(p.xz*11.);
 float wet=wxLand.y*up;
 if(wet>.002){
  float f=1.-clamp(abs(dot(normalize(p-cameraPosition),n)),0.,1.);
  float mirror=smoothstep(.41,.76,broad+.18*grain)*(.14+.65*pow(f,3.));
  vec3 sheen=mix(vec3(.51,.67,.82),vec3(.09,.128,.234),night);
  c=c*(1.-wet*.34)+wet*sheen*mirror;
  if(wxAir.z>.002&&distance(p,cameraPosition)<16.){
    vec2 cell=p.xz*2.35;float id=wxRandom(floor(cell));float age=fract(wxLand.w*1.84+id*23.);
    float ring=abs(length(fract(cell)-.5)-.36*age);
    c+=sheen*wxAir.z*up*(1.-smoothstep(.009,.045,ring))*(1.-age)*step(.58,id)*.29;
  }
 }
 if(wxLand.x>.002){
  float r=.63*broad+.37*grain;
  float mask=smoothstep(.23,.65,1.12*wxLand.x+.52*r-.28)*up;
  float lum=dot(c,vec3(.26,.6,.14));
  vec3 shade=mix(vec3(.486,.614,.786),vec3(.907,.945,1.),smoothstep(.04,.68,lum));
  shade=mix(shade,shade*vec3(1.06,.93,.93),dusk);
  shade=mix(shade,vec3(.143,.191,.294)+lum*.69,night);
  float boot=wxPrint(p);
  vec3 snowTone=shade*(.862+.158*r)+c*.064;
  snowTone*=1.-boot*vec3(.436,.357,.253);
  c=mix(c,snowTone,mask*.946);
 }
 return c;
}
`;

// Existing room views are textured outdoor panoramas. Shade them behind the glazing.
export const windowWeather=`
uniform vec4 wxAir,wxLand,wxSeason;
float winHash(vec2 p){vec3 q=fract(p.xyx*vec3(.1031,.103,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 outsideColour(vec3 c,vec2 uv){
 float leaf=smoothstep(.03,.12,c.g-max(c.r,c.b)*.92);
 c=mix(c,c.g*vec3(1.4,.59,.11),wxSeason.z*leaf);
 c=mix(c,c.g*vec3(.68,.76,.79),wxSeason.w*leaf);
 c=mix(c,vec3(.686,.778,.876)*(.48+c.g*.62),wxLand.x*leaf);
 c=mix(c,c*vec3(.67,.754,.84)+vec3(.107,.13,.168),wxAir.x);
 c=mix(c,vec3(.62,.696,.781),wxAir.y*.67);
 if(wxAir.z+wxAir.w>.004){
  for(int i=0;i<2;i++){
   float snow=step(wxAir.z,wxAir.w);
   float scale=float(i)*.6+1.;
   vec2 q=uv*vec2(68.,mix(17.,56.,snow))*scale;
   q+=wxLand.w*vec2(-.87,mix(5.,1.1,snow))/scale;
   q.x+=snow*.24*sin(wxLand.w*1.6+q.y);
   vec2 id=floor(q);float a=winHash(id);
   vec2 v=fract(q)-.22-.56*vec2(a,winHash(id+42.));
   v.y*=mix(.14,1.,snow);
   float drop=(1.-smoothstep(.018,.065,length(v)))*step(a,.64*max(wxAir.z,wxAir.w));
   c=mix(c,vec3(.92,.967,1.03),drop*mix(.41,.94,snow));
  }
 }
 return c;
}
`;

// A small orthographic depth pass supplies physical landing heights and shelter.
// The precipitation mesh is attached only for the colour pass. It is never a DXR caster.
const driftVertex=`
uniform sampler2D shelter;
uniform vec2 origin;
uniform vec4 wxSeason,wxLand,wxAir;
uniform float afterDark,walkSite;
out vec2 uvLeaf;
out vec4 tint;
flat out float mode;
float rand(float x){vec3 a=fract(vec3(x)*vec3(.1031,.1030,.0973));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float heightAt(vec2 q){
 vec2 loc=(q-origin)*vec2(1.,-1.)/64.+.5;
 return 159.9-textureLod(shelter,loc,0.).x*319.9;
}
void main(){
 float i=position.z;
 float h=rand(i+21.),b=rand(i+60.),k=rand(i+123.),seed=rand(i+84.);
 float time=wxLand.w;
 bool leaf=i>=11600.,settled=i>=12100.;
 float autumn=wxSeason.z;
 float chance=settled?(.036*wxSeason.x+.96*autumn*(.32+wxLand.z)):wxSeason.x*.32+autumn*(.934-.57*wxLand.z);
 bool rain=wxAir.z>wxAir.w;
 mode=leaf?2.:(rain?1.:0.);
 if((leaf&&seed>chance)||(!leaf&&seed>max(wxAir.z,wxAir.w))){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec2 corner=position.xy;
 uvLeaf=corner;
 float span=leaf?23.:29.;
 vec2 center=cameraPosition.xz;
 float wind=sin(time*.42+.008*center.y)*.25+.8;
 vec2 drift=leaf?vec2(.42,.085):rain?vec2(1.13,.47):vec2(.33,.077);
 vec2 xz=(vec2(h,b)-.5)*span;
 if(!settled){
   xz+=time*drift*(.69+.63*k);
   xz+=vec2(sin(time*1.32+18.*k),cos(time*.88+i*2.1))*(leaf?.61:rain?.03:.34)*wind;
 }
 xz=center+mod(xz-center+span*.5,span)-span*.5;
 // Gather a fraction of the fallen leaves into windrows against kerbs.
 // The clusters are world-anchored and use the same relief as the ground.
 float bank=0.;
 if(settled&&walkSite>.5){
   vec2 cell=floor(xz/1.42);
   float a=rand(dot(cell,vec2(14.34,5.133))+27.);
   vec2 cluster=(cell+vec2(.22+.56*a,.43+.18*sin(a*21.)))*1.42;
   vec2 q=cluster+(xz-cluster)*vec2(.69,.31);
   float obstruction=heightAt(q+vec2(.17,.084))-heightAt(q);
   bank=smoothstep(.045,.19,obstruction)*(1.-smoothstep(.65,1.3,obstruction));
   xz=mix(xz,q,clamp(.85*step(.63,a)+.58*bank,0.,1.));
 }
 float floorY=heightAt(xz);
 float speed=leaf?.71+seed*.35:rain?9.+k*4.:.83+.74*k;
 float y=settled?floorY+.027:cameraPosition.y+mod(21.*rand(i+19.)-speed*time-cameraPosition.y+9.,21.)-9.;
 float dist=distance(cameraPosition,vec3(xz.x,y,xz.y));
 float opacity=(1.-smoothstep(span*.33,span*.49,dist))*smoothstep(.37,1.63,dist);
 if(!settled)opacity*=smoothstep(.02,leaf?.23:.12,y-floorY)*smoothstep(-9.,-7.,y-cameraPosition.y);
 if(opacity<.004||floorY< -144.||y<floorY){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec3 point=vec3(xz.x,y,xz.y);
 float rad=.011+.022*rand(i+17.);
 float bright=1.-afterDark*.43;
 if(leaf){
   float a=settled?34.*k:time*(1.32+k)+52.*h;
   mat2 rot=mat2(cos(a),sin(a),-sin(a),cos(a));
   vec2 shape=corner*vec2(.78,1.);
   rad=mix(.030,.065,k)*mix(1.,1.48,autumn);
   if(settled){
    point.xz+=rot*shape*rad;
    float hx=heightAt(xz+vec2(.14,0.)),hz=heightAt(xz+vec2(0.,.14));
    vec2 slope=(vec2(hx,hz)-floorY)/.14;
    if(length(slope)>1.4)opacity=0.;
    point.y+=dot(slope,point.xz-xz);
    if(walkSite>.5){
      point.y+=-.018+.004*seed+.005*bank;
      opacity*=1.-smoothstep(.27,.7,abs(heightAt(point.xz)-point.y));
    }
    opacity*=1.-smoothstep(.2,.74,wxLand.x);
   }else{
    shape.x*=.24+.76*abs(sin(a*.95+1.5));
    point+=transpose(mat3(viewMatrix))*vec3((rot*shape)*rad,0.);
   }
   vec3 pink=mix(vec3(1.,.54,.698),vec3(1.,.923,.97),b);
   vec3 gold=mix(vec3(.658,.083,.018),vec3(1.,.673,.061),h);
   tint=vec4(mix(pink,gold,autumn)*bright*(settled?.74:1.18),opacity);
   if(walkSite>.5)tint.rgb*=mix(vec3(1.),vec3(.66,.75,.87),afterDark)*mix(1.,.77,wxAir.z);
 }else if(rain){
   point+=transpose(mat3(viewMatrix))*vec3(corner.x*(.004+.00097*dist),0.,0.);
   point+=corner.y*vec3(-.022,.165,-.008)*(.71+k*.73);
   tint=vec4(vec3(.673,.805,.98)*bright,.625*opacity);
 }else{
   point+=transpose(mat3(viewMatrix))*vec3(corner*rad,0.);
   tint=vec4(vec3(.96,1.02,1.16)*bright,opacity*(.74+.25*h));
 }
 gl_Position=projectionMatrix*viewMatrix*vec4(point,1.);
}`;
const driftFragment=`
in vec4 tint;
in vec2 uvLeaf;
flat in float mode;
uniform vec4 wxSeason;
out vec4 o;
void main(){
 vec2 p=uvLeaf;
 vec3 col=tint.rgb;float a;
 if(mode<.5){
   float f=length(p);
   a=(1.-smoothstep(.33,1.,f))*.93;
 }else if(mode<1.5){
   a=(1.-smoothstep(.05,.91,abs(p.x)))*(1.-smoothstep(.1,1.,abs(p.y)));
 }else{
   float r=length(p);float theta=atan(p.x,p.y+.00001);
   float maple=.67+.27*cos(theta*5.)+.062*cos(theta*15.);
   float petal=1.-.22*max(0.,p.y)*max(0.,1.-8.*abs(p.x))-.28*max(0.,-p.y);
   float contour=mix(petal,maple,wxSeason.z);
   a=1.-smoothstep(contour-.095,contour,r);
   col*=.87+.14*p.x+.16*(1.-smoothstep(.0,.1,abs(p.x)));
 }
 if(a*tint.a<.012)discard;
 o=vec4(col,tint.a*a);
}`;
function connect({Camera,Geometry,Attr,Mesh,Material,Target,Depth,Type,GLSL,Double,Wt}){
 let flakes,buffer,cam,mask,ox=0,oz=0,area=null,key=null,surveyed=false;
 const anchor=uni(new Float32Array(2));
 const dark=uni(0);
 function build(){
   const count=14800,pos=new Float32Array(count*12),face=new Uint16Array(count*6);
   for(let i=0;i<count;i++){
    pos.set([-1,-1,i,1,-1,i,1,1,i,-1,1,i],12*i);
    const k=i*4;face.set([k,k+1,k+2,k,k+2,k+3],i*6);
   }
   const geo=new Geometry();geo.setAttribute("position",new Attr(pos,3));geo.setIndex(new Attr(face,1));
   buffer=new Target(768,768,{depthTexture:new Depth(768,768,Type)});
   const mat=new Material({glslVersion:GLSL,side:Double,transparent:true,depthWrite:false,forceSinglePass:true,
    uniforms:{...uniforms,shelter:uni(buffer.depthTexture),origin:anchor,afterDark:dark,walkSite:uni(0)},
    vertexShader:driftVertex,fragmentShader:driftFragment});
   flakes=new Mesh(geo,mat);flakes.name="Weather";flakes.userData.noShadow=true;
   flakes.frustumCulled=false;flakes.renderOrder=901;
   cam=new Camera(-32,32,32,-32,.1,320);cam.up.set(0,0,-1);
   mask=new Material({glslVersion:GLSL,side:Double,colorWrite:true,
      vertexShader:"void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
      fragmentShader:"out vec4 o;void main(){float d=floor(gl_FragCoord.z*65535.+.5);o=vec4(floor(d/256.),mod(d,256.),0.,255.)/255.;}"});
 }
 function record(r,world,x,z,stage){
   ox=Math.round(x/8)*8;oz=Math.round(z/8)*8;anchor.value.set([ox,oz]);
   cam.position.set(ox,160,oz);cam.lookAt(ox,0,oz);cam.updateMatrixWorld();
   const prev=r.getRenderTarget(),bg=world.background,m=world.overrideMaterial,skip=[];
   world.traverseVisible(a=>{
    if(!a.isMesh&&!a.isPoints&&!a.isLine)return;
    const mat=a.material;
    if(a.userData.rainRoof)return;
    if(!a.isMesh||a.isSkinnedMesh||a.isInstancedMesh||a.geometry.isInstancedBufferGeometry||a.userData.noShadow||
       !mat?.userData?.depth||mat.transparent||!mat.depthWrite||mat.alphaToCoverage||a.geometry.attributes.skinIndex||
       /^utatsu-3[012]-/.test(a.name)||a.name==="Lookout pine")skip.push(a);
   });
   try{
    for(const obj of skip)obj.visible=false;
    world.overrideMaterial=mask;world.background=null;
    r.setRenderTarget(buffer);r.clear();r.render(world,cam);
    area=world.uuid;key=stage;surveyed=false;
   }finally{
    r.setRenderTarget(prev);world.background=bg;world.overrideMaterial=m;
    for(const obj of skip)obj.visible=true;
   }
 }
 function render(r,world,eye,stage){
   const walk=world.userData.walkExposure;
   const active=air[2]+air[3]>.002||ground[0]>.13||greenery[2]+greenery[0]>.002||
                !!walk&&ground[0]+ground[1]>.001;
   if(!active)return climate.effects?climate.effects.draw(r,world,eye,null):r.render(world,eye);
   if(!flakes){
    build();
    // A new GL context has no copy of the shelter depth texture. Without
    // invalidation a stationary camera loses its petals, rain and snow
    // until it crosses a tile boundary or switches to another location.
    r.domElement?.addEventListener?.("webglcontextrestored",()=>{
     area=null;key=null;surveyed=false;
    });
   }
   const {x,z}=eye.position;
   if(area!==world.uuid||key!==stage||Math.abs(x-ox)>11||Math.abs(z-oz)>11)record(r,world,x,z,stage);
   // Leaves and drying stone need only the depth texture. Read back the
   // CPU shelter grid once, on the first actual rain or snowfall in a tile.
   if(!surveyed&&climate.effects&&air[2]+air[3]+ground[0]>.01){
    climate.effects.record(r,buffer,ox,oz,world);surveyed=true;
   }
   if(walk)walk(buffer.depthTexture,ox,oz);
   flakes.material.uniforms.walkSite.value=walk?1:0;
   dark.value=Wt.uNight.value;
   if(climate.effects)return climate.effects.draw(r,world,eye,flakes);
   world.add(flakes);
   try{r.render(world,eye)}finally{world.remove(flakes)}
 }
 return render;
}
