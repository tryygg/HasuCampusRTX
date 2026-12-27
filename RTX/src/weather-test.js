// Loaded only by check-scenes.ps1 in a disposable WebView profile.
// Exercise the actual menu, local WOFF2 data, terrain depth and weather state.
const verify={started:false,frame(){},original(){}};
const delay=ms=>new Promise(ok=>setTimeout(ok,ms));
const assertWeather=(ok,why)=>{if(!ok)throw Error(why)};
async function waitFor(ok,limit=65000){
 const at=performance.now();
 while(!ok()){if(performance.now()-at>limit)throw Error("Timeout "+ok);await delay(35)}
}
async function weatherMenu(){
 await waitFor(()=>co.show&&Ve&&!document.getElementById("loading")&&mode&&shown>3,135000);
 verify.started=true;
 co.show("day");hR("gate");setMode(1);
 const wx=campusWeather,button=document.getElementById("wxButton");
 const panel=document.getElementById("wxPanel"),tip=button.querySelector("em");
 const key=code=>window.dispatchEvent(new KeyboardEvent("keydown",{code,bubbles:true,cancelable:true}));
 const home=nR(),language=mi;
 wx.choose("cycle",false);
 for(const [lang,title,family] of [
  ["zh","四季与天气","CN"],["tw","四季與天氣","TW"],["ja","季節と天気","JP"],["en","Seasons & weather",null]
 ]){
  Ux(lang);wx.choose("season","autumn");
  await waitFor(()=>button.getClientRects().length);
  const style=getComputedStyle(tip);
  assertWeather(tip.textContent===title+"　B"&&tip.classList.contains("st"),"tooltip "+lang);
  assertWeather(style.webkitTextStrokeColor!==style.color||parseFloat(style.webkitTextStrokeWidth)===0,"same-colour stroke "+lang);
  key("KeyB");
  assertWeather(!panel.hidden&&button.getAttribute("aria-expanded")==="true","B "+lang);
  if(family){
   const match="Weather Round "+family;
   const faces=await document.fonts.load('800 19px "' +match+'"',title);
   assertWeather(faces.length===1&&faces[0].status==="loaded","missing local font "+lang);
   assertWeather(getComputedStyle(panel.querySelector("button[data-wx]")).fontFamily.includes(match),"button font "+lang);
  }
  await document.fonts.ready;
  assertWeather(panel.querySelector("header span").textContent===title,"header "+lang);
  assertWeather(panel.scrollWidth<=panel.clientWidth+1,"panel overflow "+lang);
  const states=panel.querySelectorAll("button[data-wx]");
  assertWeather(states.length===10,"missing option");
  for(const el of states){
   assertWeather(el.scrollWidth<=el.clientWidth+1,"label clipped "+el.textContent);
   el.click();const id=el.dataset.wx,p=wx.state();
   assertWeather(id===p.season||id===p.sky,"failed to select "+id);
  }
  key("Escape");
  assertWeather(panel.hidden&&button.getAttribute("aria-expanded")==="false","Escape "+lang);
  log("Weather UI "+lang+" buttons="+states.length+" title="+title);
 }
 Ux(language);
 await tripGo("higashi","avenue");
 wx.choose("season","summer");wx.choose("sky","sun");wx.choose("strength",.86);wx.advance(90);
 const sky=kanazawa.scene.userData;
 const old=sky.walkExposure;
 assertWeather(typeof old==="function","no walk exposure");
 let updates=0;
 sky.walkExposure=(texture,...args)=>{assertWeather(texture?.isDepthTexture,"roof depth");updates++;old(texture,...args)};
 const weatherFrame=async()=>{const mark=shown;me=true;await waitFor(()=>shown>=mark+6&&outside===kanazawa.scene)};
 await weatherFrame();
 wx.choose("season","autumn");wx.advance(25);await weatherFrame();
 const leaves=wx.state().leavesLost;
 wx.choose("sky","rain");wx.advance(40);await weatherFrame();
 const wet=wx.state().wetness;
 wx.choose("sky","sun");wx.advance(3);await weatherFrame();
 const after=wx.state().wetness;
 wx.advance(60);await weatherFrame();
 const dry=wx.state().wetness;
 assertWeather(updates&&leaves>0&&wet>.6&&after<wet&&after>dry&&dry<.05,"wet ground "+[updates,leaves,wet,after,dry]);
 wx.choose("season","winter");wx.choose("sky","snow");wx.advance(76);await weatherFrame();
 const pack=wx.state().snowCover;
 wx.choose("season","spring");wx.choose("sky","rain");wx.advance(34);await weatherFrame();
 assertWeather(pack>.94&&wx.state().snowCover<.015,"melt");
 log("Weather ground "+[leaves,wet,after,dry,pack,wx.state().snowCover]+" depth passes="+updates);
 await tripGo("campus");
 assertWeather(!kanazawa&&home.every((v,i)=>Math.abs(nR()[i]-v)<.006),"return from weather");
 log("Weather checks complete");send("exit");
}
if(test)setTimeout(()=>weatherMenu().catch(e=>{log("FAIL "+e.stack);send("exit")}),1000);
