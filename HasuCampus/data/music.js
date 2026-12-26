(()=>{
const songs=window.campusTracks, audio=new Audio(), dock=document.createElement('aside');
dock.id='campusMusic';
dock.innerHTML=`<style>
body > #campusMusic,.full #campusMusic,.hide #campusMusic,.pop #campusMusic{display:none}
#campusMusic{--map-h:calc(124px * var(--u));position:absolute;top:calc(var(--edge) + var(--map-h) + 9px);left:calc(var(--edge) + (124px * var(--u) - var(--ic)) / 2);pointer-events:none}
.plan #campusMusic{--map-h:var(--mh);left:calc(var(--edge) + (var(--mw) - var(--ic)) / 2)}
.phone #campusMusic{left:var(--edge)}
.tall #campusMusic section{top:26px;max-height:calc(var(--vh) - var(--map-h) - 2 * var(--edge) - 39px)}
#note{display:block;--note:#9b8ae0;--shade:#7965c2}
#note.on{--note:#73b7eb;--shade:#528ed2}
#note em{left:100%;top:50%;transform:translate(0,-50%)}
#note[aria-expanded=true] em{display:none}
#campusMusic section{position:absolute;top:0;left:calc(var(--ic) + 10px);padding:16px 18px;width:min(324px,100vw - var(--ic) - 2 * var(--edge) - 10px);max-height:calc(var(--vh) - var(--map-h) - 2 * var(--edge) - 12px);overflow:auto;font-size:14px;font-weight:700}
#campusMusic header,#campusMusic nav,#campusMusic label{display:flex;align-items:center;gap:8px}
#campusMusic header{justify-content:space-between}
#campusMusic header b{font-size:19px}
#campusMusic small{color:var(--ink2);font-variant-numeric:tabular-nums}
#campusMusic select{display:block;width:100%;margin:10px 0;padding:9px 8px;border-radius:12px;border:1px solid var(--line);background:var(--paper2);color:var(--ink);font:inherit;cursor:pointer}
#campusMusic nav{gap:5px;border-bottom:1px solid var(--line);padding-bottom:12px}
#campusMusic nav button{text-align:center;flex:1;background:var(--paper2);color:var(--ink);border-radius:20px;min-height:35px;font-size:14px;font-weight:700}
#campusMusic nav button:hover,#campusMusic #play{background:var(--lime);color:#1f4a3d}
#campusMusic #play:hover{filter:brightness(1.06)}
#campusMusic label{margin-top:10px;color:var(--ink2)}
#campusMusic input{flex:1;min-width:0;margin:0;accent-color:var(--mint-d);cursor:pointer}
#campusMusic label b{width:4.5em}
#campusMusic output{width:2.2em;text-align:right;font-variant-numeric:tabular-nums}
@media(max-height:520px){#campusMusic section{top:calc(-1 * var(--map-h));max-height:calc(var(--vh) - 2 * var(--edge) - 9px)}}
</style>
<button type="button" class="tool" id="note" aria-label="背景音乐" aria-controls="musicPanel" aria-expanded="false">
<svg viewBox="0 0 64 64" aria-hidden="true">
<path d="M22 38V15Q22 12 26 11L50 6Q55 5 55 10V40C55 51 36 56 34 46Q32 36 47 34V22L30 26V46C30 57 10 62 8 52Q6 41 22 38Z" fill="var(--note)" stroke="white" stroke-width="7" stroke-linejoin="round" paint-order="stroke"/>
<path d="M8 49Q20 53 30 43V46C30 57 10 62 8 52ZM34 43Q46 47 55 37V40C55 51 36 56 34 46Z" fill="var(--shade)"/>
<path d="M27 16L50 11" stroke="white" stroke-linecap="round" stroke-width="2.6"/>
</svg><em class="st">音乐</em></button>
<section id="musicPanel" class="paper" aria-label="背景音乐" hidden>
<header><b>音乐</b><small><span></span>　<time>0:00</time></small></header>
<select aria-label="选择音乐"></select>
<nav aria-label="播放控制"><button id="prev">上一首</button><button id="play">播放</button><button id="next">下一首</button><button id="mode">随机</button></nav>
<label><b>音乐</b><input type="range" min="0" max="100"><output></output></label>
<label><b>环境声</b><input id="natureLevel" type="range" min="0" max="100"><output></output></label>
<label><b>脚步</b><input id="stepLevel" type="range" min="0" max="100"><output></output></label>
<label><b>跑步换气</b><input id="airLevel" type="range" min="0" max="100"><output></output></label>
</section>`;
document.body.append(dock);
const q=s=>dock.querySelector(s), sel=q('select'),vol=q('input'),panel=q('section'),note=q('#note');
for(const [name,start] of [['stepLevel',46],['airLevel',27],['natureLevel',44]]){const slider=q('#'+name);slider.value=localStorage[name]??start;slider.oninput=()=>localStorage[name]=slider.value}
let group;
songs.forEach((t,i)=>{if(group?.label!==t.group){group=document.createElement('optgroup');group.label=t.group;sel.append(group)} group.append(new Option(t.title,i))});
let mode=localStorage.campusMode||'随机',bag=[],history=[],enabled=localStorage.campusOn!=='0',ready=false;
vol.value=localStorage.campusVolume??40;
vol.oninput=()=>{audio.volume=vol.value/100;localStorage.campusVolume=vol.value};vol.oninput();
function render(){
 note.classList.toggle('on',!audio.paused);note.setAttribute('aria-label','背景音乐 · '+songs[sel.selectedIndex].title);
 q('span').textContent=songs[sel.selectedIndex].group+' · '+(sel.selectedIndex+1)+' / '+songs.length;
 q('#play').textContent=audio.paused?'播放':'暂停';q('#mode').textContent=mode;
}
function start(){enabled=true;localStorage.campusOn='1';audio.play().catch(e=>{if(e.name!=='AbortError'){render();q('span').textContent='点击播放以开启音乐'}})}
function choose(i,play=true,save=true){
 if(save&&audio.src)history.push(sel.selectedIndex);
 sel.selectedIndex=i;localStorage.campusSong=i;audio.src=songs[i].f;render();if(play)start()
}
function next(){
 if(mode==='随机'){
 if(!bag.length)bag=songs.map((_,i)=>i).filter(i=>i!==sel.selectedIndex);
 choose(bag.splice(Math.floor(Math.random()*bag.length),1)[0])
 }else choose((sel.selectedIndex+1)%songs.length)
}
audio.onplaying=audio.onpause=render;audio.onended=()=>mode==='单曲'?start():next();
audio.onerror=()=>{q('span').textContent='读取失败，请切换曲目'};
q('#next').onclick=next;q('#prev').onclick=()=>choose(history.pop()??(sel.selectedIndex+songs.length-1)%songs.length,true,false);
q('#play').onclick=()=>{if(audio.paused)start();else{enabled=false;localStorage.campusOn='0';audio.pause()}};
q('#mode').onclick=()=>{localStorage.campusMode=mode=({随机:'顺序',顺序:'单曲',单曲:'随机'})[mode];render()};
sel.onchange=()=>{bag=[];choose(sel.selectedIndex,true,false)};
function expand(value){
 if(!value&&dock.contains(document.activeElement))document.activeElement.blur();
 panel.hidden=!value;
 note.setAttribute('aria-expanded',String(value));
}
for(const slider of panel.querySelectorAll('input')){
 const show=()=>slider.nextElementSibling.value=slider.value;
 slider.addEventListener('input',show);
 show();
}
note.onclick=()=>{expand(panel.hidden);if(enabled&&audio.paused)start()};
for(const ev of ['pointerdown','pointerup','click','keydown','wheel'])dock.addEventListener(ev,e=>{
 if(e.type==='keydown' && !['Escape','Space','Enter','ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Home','End'].includes(e.code))return;
 e.stopPropagation();
 if(e.key==='Escape')expand(false)
});
document.addEventListener('pointerdown',e=>{if(!dock.contains(e.target)){expand(false);if(ready&&enabled&&audio.paused)start()}},true);
document.addEventListener('keydown',e=>{
 if(panel.hidden)return;
 if(e.key==='Escape'){e.stopPropagation();expand(false)}
 else if(!dock.contains(e.target)||['KeyT','KeyC','KeyR'].includes(e.code))expand(false);
},true);
const time=q('time');
audio.ontimeupdate=()=>{let t=Math.floor(audio.currentTime);time.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
document.addEventListener('keydown',()=>{if(enabled&&audio.paused)start()},true);
function init(){
 
 ready=true;dock.hidden=false;choose(songs[+localStorage.campusSong]?+localStorage.campusSong:0,enabled,false)
}
dock.hidden=true;init()
})();

