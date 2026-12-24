(()=>{
const songs=window.campusTracks, audio=new Audio(), dock=document.createElement('aside');
dock.id='campusMusic';
dock.innerHTML=`<style>
#campusMusic{position:fixed;right:18px;bottom:18px;z-index:2147483000;color:#215344;font:600 14px system-ui;pointer-events:auto}
#campusMusic button{background:#fff;color:#215344;padding:8px 12px;border-radius:24px;cursor:pointer;font:inherit}
#campusMusic button:hover{background:#d7f7eb}
#campusMusic #note{float:right;text-align:center;display:grid;place-items:center;font-size:21px;box-shadow:0 2px 10px #153f3640;width:44px;height:44px;padding:0}
#campusMusic #note.on,#campusMusic #play{background:#23856e;color:white;border:2px solid white}
#campusMusic section{width:min(320px,85vw);padding:15px;background:#fffffff5;border-radius:20px;margin-bottom:9px;box-shadow:0 5px 22px #133b3544}
#campusMusic select{display:block;width:100%;margin:10px 0;padding:8px;border-radius:10px;background:white;border:1px solid #a8cfbf;color:inherit}
#campusMusic label{display:flex;align-items:center;gap:10px;margin-top:12px}
#campusMusic input{flex:1;accent-color:#23856e}
</style><section hidden><span></span><select aria-label="选择音乐"></select>
<button id="prev">上一首</button> <button id="play">播放</button> <button id="next">下一首</button> <button id="mode">随机</button>
<label>音乐<input type="range" min="0" max="100"></label><label>脚步<input id="stepLevel" type="range" min="0" max="100"></label><label>跑步换气<input id="airLevel" type="range" min="0" max="100"></label></section><button id="note" aria-label="背景音乐">♫</button>`;
document.body.append(dock);
const q=s=>dock.querySelector(s), sel=q('select'),vol=q('input'),panel=q('section'),note=q('#note');
for(const [name,start] of [['stepLevel',46],['airLevel',27]]){const slider=q('#'+name);slider.value=localStorage[name]??start;slider.oninput=()=>localStorage[name]=slider.value}
let group;
songs.forEach((t,i)=>{if(group?.label!==t.group){group=document.createElement('optgroup');group.label=t.group;sel.append(group)} group.append(new Option(t.title,i))});
let mode=localStorage.campusMode||'随机',bag=[],history=[],enabled=localStorage.campusOn!=='0',ready=false;
vol.value=localStorage.campusVolume??40;
vol.oninput=()=>{audio.volume=vol.value/100;localStorage.campusVolume=vol.value};vol.oninput();
function render(){
 note.classList.toggle('on',!audio.paused);note.title='背景音乐 · '+songs[sel.selectedIndex].title;
 q('span').textContent=songs[sel.selectedIndex].group+' · '+(sel.selectedIndex+1)+' / '+songs.length;
 q('#play').textContent=audio.paused?'播放':'暂停';q('#mode').textContent=mode;
}
function start(){enabled=true;localStorage.campusOn='1';audio.play().catch(e=>{if(e.name!=='AbortError'){render();panel.hidden=false;q('span').textContent='点击播放以开启音乐'}})}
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
audio.onerror=()=>{panel.hidden=false;q('span').textContent='读取失败，请切换曲目'};
q('#next').onclick=next;q('#prev').onclick=()=>choose(history.pop()??(sel.selectedIndex+songs.length-1)%songs.length,true,false);
q('#play').onclick=()=>{if(audio.paused)start();else{enabled=false;localStorage.campusOn='0';audio.pause()}};
q('#mode').onclick=()=>{localStorage.campusMode=mode=({随机:'顺序',顺序:'单曲',单曲:'随机'})[mode];render()};
sel.onchange=()=>{bag=[];choose(sel.selectedIndex,true,false)};
note.onclick=()=>{panel.hidden=!panel.hidden;if(enabled&&audio.paused)start()};
for(const ev of ['pointerdown','pointerup','click','keydown','keyup','wheel'])dock.addEventListener(ev,e=>{e.stopPropagation();if(e.key==='Escape')panel.hidden=true});
document.addEventListener('pointerdown',e=>{if(!dock.contains(e.target)){panel.hidden=true;if(ready&&enabled&&audio.paused)start()}},true);
const time=document.createElement('small');time.style.float='right';panel.prepend(time);
audio.ontimeupdate=()=>{let t=Math.floor(audio.currentTime);time.textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
document.addEventListener('keydown',()=>{if(enabled&&audio.paused)start()},true);
function init(){
 
 ready=true;dock.hidden=false;choose(songs[+localStorage.campusSong]?+localStorage.campusSong:0,enabled,false)
}
dock.hidden=true;init()
})();

