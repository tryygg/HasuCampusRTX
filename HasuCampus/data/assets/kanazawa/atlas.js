// Built into the existing travel panel. Photographs live here only.
// The actual destination is a streamed geometry file and a validated camera.
import {destinations, chapters} from "./destinations.js";
export {destinations};

const covers=new Set(["station","kenrokuen","higashi","kazuemachi","omicho","utatsu"]);
const featured=["utatsu","ice","omicho","yunokuni","higashi","tatemachi","akaneya"];
const normal=s=>s.normalize("NFKC").toLowerCase().replace(/[\s·・ー'’_-]+/gu,"");
const glyph=(path,n=18)=>'<svg width="'+n+'" height="'+n+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">'+path+'</svg>';
const camera=glyph('<path d="M4 7h3l2-3h6l2 3h3a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2Z"/><circle cx="12" cy="13" r="3.6"/>');
const goBack=glyph('<path d="m14.5 5-7 7 7 7"/>',21);
const school=glyph('<path d="m2 8 10-5 10 5-10 5L2 8Zm4 3v6c4 3 8 3 12 0v-6m4-3v8"/>',17);
const searchIcon=glyph('<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',16);
const cross=glyph('<path d="m5 5 14 14M5 19 19 5"/>',22);
const pin='<svg width="23" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 23C8.6 19 3.5 13.4 3.5 9a8.5 8.5 0 1 1 17 0c0 4.4-5.1 10-8.5 14Z" fill="#4dbb97"/><circle cx="12" cy="9" r="3.3" fill="white"/></svg>';
const words=[
 ["全部","活动记录","搜地点或店名","清空搜索","没找到这个地点","拍照机位","返回地点","关闭","返回校园","处","个机位","默认位置","正在这里","期"],
 ["全部","活動記錄","搜尋地點或店名","清除搜尋","找不到這個地點","拍照機位","返回地點","關閉","返回校園","處","個機位","預設位置","正在這裡","期"],
 ["すべて","活動記録","地名・店名で検索","検索をクリア","場所が見つかりません","撮影スポット","場所一覧","閉じる","学園に戻る","か所","か所","出発地点","現在地","期"],
 ["All","Story","Search places","Clear search","No places found","Photo spots","Back to places","Close","Back to campus"," places"," views","Start here","You are here",""]
];
export function tripImage(id,view){
 const file=view&&!destinations[id].views[view].cover?"album/"+id+"-"+view:
  id==="utatsu"?"card":covers.has(id)?id:"album/"+id;
 return "assets/kanazawa/"+file+".webp";
}

function element(tag,cls,content){
 const n=document.createElement(tag);n.className=cls;
 if(content!=null)n.textContent=content;
 if(tag==="button")n.type="button";
 return n;
}
function named(node,s){
 node.setAttribute("aria-label",s);node.title=s;
}
const all=Object.keys(destinations);
const index=new Map(all.map(id=>{
 const d=destinations[id];
 const words=[id,...d.name.flat(),...Object.values(d.views).flatMap(v=>v.name)];
 return [id,normal(words.join(" "))];
}));

export function createAtlas({panel,trigger,language,caption,visit,preview,prime}){
 const css=document.createElement("style");css.textContent=styles;document.head.append(css);
 panel.innerHTML='<header><span class="ka-pin">'+pin+'</span><button type="button" class="ka-back">'+goBack+'</button>'+
  '<h2></h2><span class="ka-count" aria-live="polite"></span>'+
  '<label class="ka-find">'+searchIcon+'<input type="search" autocomplete="off" spellcheck="false" maxlength="56"></label>'+
  '<button type="button" class="ka-close close-trips">'+cross+'</button></header>'+
  '<nav><div class="ka-chips"></div><span class="ka-hint"></span>'+
  '<button type="button" class="ka-home back-campus">'+school+'<span class="ka-hometext"></span></button></nav>'+
  '<div class="ka-grid"></div>';
 const find=s=>panel.querySelector(s);
 const back=find(".ka-back"),close=find(".ka-close"),home=find(".ka-home"),input=find("input"),grid=find(".ka-grid"),chips=find(".ka-chips");
 let selected="all",detail=null,current=null,scroll=0;
 if(prime){
  trigger.addEventListener("pointerenter",prime);
  trigger.addEventListener("focus",prime);
 }
 function hide(){
  preview?.(null);
  if(!panel.hidden&&!detail)scroll=grid.scrollTop;
  panel.hidden=true;trigger.setAttribute("aria-expanded","false");
  input.blur();detail=null;
 }
 function shut(){hide();trigger.focus({preventScroll:true});}
 function homeward(){hide();visit("campus");}
 function open(active){
  if(!panel.hidden)return;
  prime?.();
  current=active;
  panel.hidden=false;
  trigger.setAttribute("aria-expanded","true");
  const t=words[language()];
  input.placeholder=t[2];input.setAttribute("aria-label",t[2]);
  named(back,t[6]);named(close,t[7]);named(home,t[8]);
  find(".ka-hometext").textContent=t[8];home.hidden=!current;
  find("nav").setAttribute("aria-label",caption());
  panel.setAttribute("aria-label",caption());
  chips.replaceChildren();
  for(const [id,label] of [["all",t[0]],...Object.keys(chapters).map(x=>[x,x+t[13]]),["story",t[1]]]){
   const chip=element("button","ka-chip",label);chip.dataset.chapter=id;
   chip.onclick=()=>{selected=id;input.value="";render();};
   chips.append(chip);
  }
  render(scroll);
 }
 function gallery(id){
  preview?.(id);
  scroll=grid.scrollTop;detail=id;render();
  back.focus({preventScroll:true});
 }
 function overview(){
  const was=detail;detail=null;render(scroll);
  find('[data-photos="'+was+'"]')?.focus({preventScroll:true});
 }
 function card(id,key,ep,lang,t){
  const place=destinations[id],shot=key?place.views[key]:null;
  const [name,note]=place.name[lang],title=shot?shot.name[lang]:detail?t[11]:name;
  const node=element("div","ka-card"),button=element("button","stop"),img=document.createElement("img");
  button.dataset.walk=id;if(key)button.dataset.pose=key;
  img.alt="";img.width=512;img.height=288;img.decoding="async";img.loading="lazy";img.draggable=false;
  img.src=tripImage(id,key);
  const here=!detail&&id===current;
  button.setAttribute("aria-current",String(here));
  button.append(img,element("b","",title));
  if(!detail)button.append(element("small","",here?t[12]:note));
  if(ep)button.append(element("span","ka-number","#"+ep));
  button.title=detail?title:name+" · "+note;
  if(preview){
   button.onpointerenter=button.onfocus=()=>preview(id);
   button.onpointerleave=button.onblur=()=>preview(null);
  }
  button.onclick=()=>{hide();visit(id,key);};
  node.append(button);
  const count=Object.keys(place.views).length;
  if(!detail&&count){
   const more=element("button","ka-photos");more.dataset.photos=id;
   more.innerHTML=camera+count;
   named(more,name+" · "+t[5]+" ("+count+")");
   more.onclick=()=>gallery(id);node.append(more);
  }
  return node;
 }
 function render(at=0){
  const lang=language(),t=words[lang],group=chapters[selected],q=normal(input.value);
  const items=document.createDocumentFragment();
  for(const chip of chips.children)chip.setAttribute("aria-pressed",String(chip.dataset.chapter===selected));
  panel.toggleAttribute("data-gallery",!!detail);
  chips.hidden=!!detail;find(".ka-find").hidden=!!detail;find(".ka-pin").hidden=!!detail;
  find(".ka-hint").hidden=back.hidden=!detail;
  find("h2").textContent=detail?destinations[detail].name[lang][0]:caption();
  let n=0;
  if(detail){
   const keys=Object.keys(destinations[detail].views);
   find(".ka-hint").textContent=t[5]+" · "+destinations[detail].name[lang][1];
   for(const key of keys)items.append(card(detail,key,null,lang,t));
   items.append(card(detail,"",null,lang,t));n=keys.length;
  }else{
   const list=group?Object.keys(group):selected==="story"?featured:all;
   for(const id of list){
    if(q&&!index.get(id).includes(q))continue;
    items.append(card(id,"",group?.[id],lang,t));n++;
   }
  }
  if(!n){
   const empty=element("div","ka-empty",t[4]),reset=element("button","",t[3]);
   reset.onclick=()=>{input.value="";render();input.focus();};
   empty.append(reset);items.append(empty);
  }
  find(".ka-count").textContent=n+(detail?t[10]:t[9]);
  grid.replaceChildren(items);grid.scrollTop=at;
 }
 close.onclick=shut;back.onclick=overview;home.onclick=homeward;
 input.oninput=()=>render();
 document.addEventListener("pointerdown",e=>{
  if(!panel.hidden&&!panel.contains(e.target)&&!trigger.contains(e.target))hide();
 },true);
 window.addEventListener("keydown",e=>{
  if(panel.hidden)return;
  if(e.code==="Escape"&&!e.isComposing){
   e.stopImmediatePropagation();e.preventDefault();
   if(detail)overview();
   else if(input.value){input.value="";render();}
   else shut();
  }else if(e.target===input){
   e.stopImmediatePropagation();
   if(e.code==="Enter"&&!e.isComposing&&grid.querySelectorAll(".stop").length===1)grid.querySelector(".stop").click();
  }
 },true);
 // Keep map gestures and selection shortcuts out of a typed search.
 panel.addEventListener("wheel",e=>e.stopPropagation(),{passive:true});
 input.addEventListener("keyup",e=>e.stopPropagation());
 return {open,hide};
}

const styles=`
#kanazawa-picker:not([hidden]){
 display:flex;flex-flow:column;position:absolute;z-index:9;pointer-events:auto;
 left:var(--edge);bottom:calc(var(--edge) + 94px);box-sizing:border-box;
 width:min(736px,64vw);height:min(660px,calc(100% - var(--edge) - 176px));
 color:var(--ink);background:var(--paper);border-radius:24px;box-shadow:var(--shadow);
 padding:18px 7px 13px 17px;text-shadow:none;overflow:hidden;overscroll-behavior:contain
}
#kanazawa-picker [hidden]{display:none!important}
#kanazawa-picker button{font:inherit;line-height:1.22;color:var(--ink);text-align:left;box-sizing:border-box}
#kanazawa-picker button:focus-visible{outline:2px solid #f38ab0;outline-offset:1px}
#kanazawa-picker :is(header,nav,.ka-find,.ka-close,.ka-photos,.ka-back,.ka-home,.ka-chips){display:flex;align-items:center}
#kanazawa-picker header{gap:8px;padding:0 11px 0 3px;min-height:34px}
#kanazawa-picker header h2{font-size:22px;line-height:1.3;margin:0;font-weight:800;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#kanazawa-picker .ka-count{color:var(--ink2);font-size:13px;font-weight:700;white-space:nowrap}
#kanazawa-picker .ka-find{margin-left:auto;padding:0 11px;gap:7px;height:34px;background:var(--paper2);border-radius:17px;color:var(--ink2);border:1px solid transparent}
#kanazawa-picker .ka-find:focus-within{border-color:#f17da8}
#kanazawa-picker .ka-find input{background:transparent;outline:0!important;font:inherit;font-size:14px;width:155px;min-width:0;border:0;box-shadow:none;color:var(--ink);padding:0;margin:0;user-select:text}
#kanazawa-picker .ka-find input::placeholder{color:var(--ink2);opacity:.87}
#kanazawa-picker .ka-back,#kanazawa-picker .ka-close{width:35px;height:35px;flex-shrink:0;justify-content:center;border-radius:50%}
#kanazawa-picker .ka-close{margin-left:3px}
#kanazawa-picker .ka-find[hidden]+.ka-close{margin-left:auto}
#kanazawa-picker .ka-close:hover,#kanazawa-picker .ka-back:hover{color:var(--pick);background:var(--petal,#ffedf3)}
#kanazawa-picker .ka-back{background:var(--paper2);margin-left:1px}
#kanazawa-picker nav{gap:7px;flex-shrink:0;margin:12px 11px 8px 3px;justify-content:space-between}
#kanazawa-picker .ka-chips{gap:6px;min-width:0;overflow-x:auto;scrollbar-width:none}
#kanazawa-picker .ka-chip,#kanazawa-picker .ka-home{
 border-radius:22px;background:var(--paper2);color:var(--ink2);font-size:14px;font-weight:700;
 padding:8px 15px;white-space:nowrap;justify-content:center;gap:5px;transition:background .14s,color .14s
}
#kanazawa-picker .ka-chip[aria-pressed=true]{color:#fff;background:#278268}
#kanazawa-picker .ka-home{color:var(--pick);background:var(--petal,#fff0f5);flex-shrink:0}
#kanazawa-picker .ka-chip:is(:hover,:focus-visible){box-shadow:inset 0 0 0 2px #52be9b}
#kanazawa-picker .ka-home:hover{box-shadow:inset 0 0 0 2px #ef8cad}
#kanazawa-picker .ka-hint{font-size:14px;color:var(--ink2);padding-left:2px;line-height:1.32}
#kanazawa-picker .ka-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 10px;
 min-height:0;overflow-y:auto;align-content:start;overscroll-behavior:contain;scrollbar-gutter:stable;
 scrollbar-width:thin;scrollbar-color:var(--line) transparent;padding:3px 6px 5px 0;touch-action:pan-y}
#kanazawa-picker .ka-card{position:relative;min-width:0}
#kanazawa-picker .stop{display:block;width:100%;text-align:left;padding:1px;border-radius:16px}
#kanazawa-picker .stop img{display:block;aspect-ratio:16/9;width:100%;height:auto;border-radius:16px;object-fit:cover;box-sizing:border-box;border:3px solid transparent;margin-bottom:4px;transition:border-color .13s}
#kanazawa-picker .stop b,#kanazawa-picker .stop small{display:block;margin-inline:5px;white-space:nowrap;text-overflow:ellipsis;overflow:hidden}
#kanazawa-picker .stop b{font-size:16px;line-height:1.41;font-weight:700}
#kanazawa-picker .stop small{font-size:12px;color:var(--ink2);line-height:1.48}
#kanazawa-picker .stop:is(:hover,:focus-visible,[aria-current=true]){color:var(--pick)}
#kanazawa-picker .stop:is(:hover,:focus-visible,[aria-current=true]) img{border-color:#f17da8}
#kanazawa-picker .ka-photos{position:absolute;right:9px;top:9px;min-width:40px;height:29px;gap:5px;padding:0 8px;justify-content:center;
 border-radius:18px;font-size:13px;font-weight:800;background:#fffefaed;color:#205945;box-shadow:0 1px 5px #17362630}
#kanazawa-picker .ka-photos:is(:hover,:focus-visible){background:#fff0f5;color:#a52a62;box-shadow:0 0 0 2px #f17da8}
#kanazawa-picker .ka-number{position:absolute;top:11px;left:10px;padding:3px 6px;border-radius:6px;background:#173832b5;color:#fff;pointer-events:none;font-size:12px;font-weight:700}
#kanazawa-picker .ka-empty{grid-column:1/-1;text-align:center;font-size:15px;color:var(--ink2);margin:27px auto}
#kanazawa-picker .ka-empty button{display:block;margin:14px auto;color:var(--pick);font-size:14px;font-weight:700}
#kanazawa-picker[data-gallery] .ka-grid{row-gap:8px}
#kanazawa-trip[aria-expanded=true] svg{transform:rotate(-90deg)}
#kanazawa-trip span{min-width:0}
#kanazawa-trip small{max-width:178px;white-space:nowrap;text-overflow:ellipsis;overflow:hidden}
@media(max-width:1050px){
 #kanazawa-picker:not([hidden]){width:min(634px,65vw);padding:13px 5px 10px 12px}
 #kanazawa-picker .ka-chip,#kanazawa-picker .ka-home{font-size:13px;padding:7px 10px}
 #kanazawa-picker .ka-chips{gap:4px}
 #kanazawa-picker .ka-grid{gap:10px 5px}
 #kanazawa-picker .ka-find input{width:118px}
 #kanazawa-picker .stop b{font-size:14px}
 #kanazawa-picker .stop small{font-size:11px}
}
@media(max-width:760px),(max-height:550px){
 #kanazawa-picker:not([hidden]){width:min(632px,calc(100% - var(--edge)*2));height:auto;max-height:calc(100% - var(--edge) - 92px);top:calc(var(--edge) + 53px);bottom:10px;padding:10px 3px 7px 10px;border-radius:18px}
 #kanazawa-picker header{min-height:30px;gap:5px;padding-right:6px}
 #kanazawa-picker header h2{font-size:17px}
 #kanazawa-picker .ka-find{height:29px;gap:4px;padding:0 9px}
 #kanazawa-picker .ka-find input{width:92px;font-size:12px}
 #kanazawa-picker .ka-close,#kanazawa-picker .ka-back{width:29px;height:29px}
 #kanazawa-picker .ka-chip,#kanazawa-picker .ka-home{font-size:12px;padding:7px 10px}
 #kanazawa-picker nav{margin:6px 8px 4px 3px}
 #kanazawa-picker .ka-photos{height:26px;top:7px;right:7px;gap:4px;padding:0 7px;font-size:12px}
 #kanazawa-picker .ka-photos svg{width:16px}
 #kanazawa-picker .ka-count{font-size:11px}
 #kanazawa-picker .stop b{font-size:13px}
 #kanazawa-picker .stop small{font-size:11px}
 #kanazawa-picker .stop img{border-radius:12px;margin-bottom:1px}
 #kanazawa-picker .ka-number{left:7px;top:8px;font-size:10px}
 #kanazawa-trip small{max-width:135px}
}
@media(max-width:540px){
 #kanazawa-picker .ka-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 #kanazawa-picker .ka-chip,#kanazawa-picker .ka-home{padding:7px 9px}
 #kanazawa-picker .ka-find input{width:78px}
 #kanazawa-picker .ka-count{display:none}
 #kanazawa-picker .ka-hint{font-size:12px}
 #kanazawa-picker .ka-home .ka-hometext{display:none}
 #kanazawa-picker .ka-chip{font-size:11px}
}
@media(max-height:410px) and (min-width:721px){
 #kanazawa-picker:not([hidden]){top:calc(var(--edge) + 33px);bottom:5px;max-height:none}
 #kanazawa-picker nav{margin-block:4px 0}
}
`;
