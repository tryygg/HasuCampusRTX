// Select the texture pack before loading the application.
// Use the rendering canvas itself. Three reuses its bound context without
// overriding the successful power preference or changing its alpha handling.
// Only persist a fallback after a frame has rendered. Never extend the expiry
// on cache hits, so a temporary GPU problem cannot lock in lower quality.
const profileKey='hasunosora_graphics_v1',retryKey=profileKey+'_retry'
const browser=navigator.userAgent
const brief=value=>String(value).replace(/\s+/g,' ').slice(0,360)
function clearProfile(){try{localStorage.removeItem(profileKey)}catch{}}
const lossKey=profileKey+'_mobile_loss'
let saved,previousFailure,firstCode,previousLoss,reloading=false
// Consume once, but keep the guard for the entire retried page, even after ready().
try{
 const loss=sessionStorage.getItem(lossKey)
 sessionStorage.removeItem(lossKey)
 if(loss)previousLoss=brief(loss)
}catch{}
try{
 const item=JSON.parse(localStorage.getItem(profileKey))
 if(item?.browser===browser&&item.until>Date.now()&&[1,2].includes(item.level))saved=item
 else if(item)clearProfile()
}catch{}
try{
 const item=JSON.parse(sessionStorage.getItem(retryKey))
 sessionStorage.removeItem(retryKey)
 if(item?.until>Date.now()&&typeof item.message==='string'){
  previousFailure=brief(item.message)
  if(['GFX-04','GFX-07','GFX-08'].includes(item.code))firstCode=item.code
 }
}catch{}
const attempts=previousFailure?[previousFailure]:[]
let view=document.getElementById('view'),level=0
const profiles=['high-performance','default','low-power']
async function startGraphics(){
 const order=previousFailure?[2]:[...new Set([saved?.level??0,0,1,2])]
 for(const [i,index] of order.entries()){
  if(i){
   // A lost context stays bound to its canvas. Replace it before the app
   // attaches controls and context restoration handlers.
   const next=view.cloneNode(false)
   view.replaceWith(next)
   view=next
   await new Promise(resolve=>setTimeout(resolve,i===1?350:950))
  }
  let reason='',context
  const onError=e=>{if(e.statusMessage)reason=brief(e.statusMessage)}
  view.addEventListener('webglcontextcreationerror',onError)
  try{
   context=index===0?view.getContext('webgl2',{alpha:true,depth:true,stencil:false,antialias:false,
    premultipliedAlpha:true,preserveDrawingBuffer:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:false})
    :index===1?view.getContext('webgl2')
    :view.getContext('webgl2',{powerPreference:'low-power',alpha:false,depth:true,stencil:false,antialias:false})
   if(context&&!context.isContextLost()){
    level=index
    attempts.push(profiles[index]+' OK')
    return context
   }
   if(context)reason='context lost'
  }catch(e){reason=brief(e)}
  finally{view.removeEventListener('webglcontextcreationerror',onError)}
  try{context?.getExtension('WEBGL_lose_context')?.loseContext()}catch{}
  if(index===saved?.level)clearProfile()
  attempts.push(profiles[index]+' failed — '+(reason||'null (no statusMessage)'))
 }
 return null
}
function checkLegacy(){
 // Diagnostic only. Three r170 requires WebGL 2.
 try{
  const legacy=document.createElement('canvas').getContext('webgl')
  if(!legacy)return 'false'
  legacy.getExtension('WEBGL_lose_context')?.loseContext()
  return 'true'
 }catch(e){return brief(e)}
}
const gl=await startGraphics()
const legacyStatus=gl?null:checkLegacy()
let failure='',started=false
globalThis.__campusGraphics={
 level,
 reset(){clearProfile();location.reload()},
 ready(){
  started=true
  if(level&&level!==saved?.level){
   try{localStorage.setItem(profileKey,JSON.stringify({browser,level,until:Date.now()+86400000}))}catch{}
  }
 }
}
// A failed module cannot be imported again safely. One fresh page in safe
// mode is permitted for confirmed GPU startup errors only.
function graphicsError(code,error){
 if(reloading)return
 failure=brief(error)
 if(saved?.level===level)clearProfile()
 if(!started&&level!==2&&!previousFailure&&!previousLoss){
  try{
   const message=attempts.join(', ')+' / '+code+' '+failure
   sessionStorage.setItem(retryKey,JSON.stringify({code,message,until:Date.now()+60000}))
   if(sessionStorage.getItem(retryKey)){
    reloading=true
    // Allow the GPU process to recover before a single fresh safe-mode boot.
    if(code==='GFX-07'||gl?.isContextLost())setTimeout(()=>location.reload(),2000)
    else location.reload()
    return
   }
  }catch{}
 }
 showStartupError(true,false,code)
}
const mobile=/Mobile|iPad|iPhone|Android/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)
const supported=!!gl&&typeof DecompressionStream!=='undefined'
let astc=false
try{astc=!!gl?.getExtension('WEBGL_compressed_texture_astc')}catch{}
globalThis.__CAMPUS_TIER__=!supported?'none':!mobile?'desktop':astc?'phone':'phone-old'
const flower=document.querySelector('#loading svg')?.cloneNode(true)
const copy={
 'zh-CN':['加载需要一点时间，请稍候。','加载暂时没有进展，请检查网络。','网络已断开，请检查连接。','画面暂时中断','正在尝试恢复画面。','画面未能恢复，请重新加载校园。','校园启动失败，请重新加载。','错误详情','复制诊断信息','已复制','请选中下方文字复制'],
 'zh-Hant':['載入需要一點時間，請稍候。','載入暫時沒有進展，請檢查網路。','網路已中斷，請檢查連線。','畫面暫時中斷','正在嘗試恢復畫面。','無法恢復畫面，請重新載入校園。','無法啟動校園，請重新載入。','錯誤詳情','複製診斷資訊','已複製','請選取下方文字複製'],
 ja:['読み込みに少し時間がかかっています。','読み込みが進まない場合は、通信環境をご確認ください。','ネットワーク接続をご確認ください。','画面の表示が中断されました','画面を復元しています。','復元できませんでした。再読み込みしてください。','起動できませんでした。再読み込みしてください。','エラーの詳細','診断情報をコピー','コピーしました','下のテキストを選択してコピーしてください'],
 en:['Still loading. Thanks for waiting.','Loading has stalled. Check your connection.','You’re offline. Check your connection.','Display interrupted','Restoring the display…','Unable to restore the display. Reload the campus.','Unable to start the campus. Please reload.','Error details','Copy diagnostics','Copied','Select the text below to copy it.']
}
let lastProgress=performance.now(),recoveryTimer
const loadingText=document.getElementById('loadingText')
const greeting=loadingText.textContent
function progressHint(){
 const age=performance.now()-lastProgress
 const i=navigator.onLine===false?2:age>=30000?1:age>=15000?0:-1
 const lang=document.documentElement.lang
 const text=i<0?greeting:copy[lang][i]
 if(loadingText.textContent!==text){
  loadingText.lang=i<0?'ja':lang
  loadingText.textContent=text
  loadingText.style.fontFamily=i<0?'':'system-ui,sans-serif'
 }
}
// Mobile discards uploaded texture data. Rebuild on a fresh page once,
// without changing the graphics profile or chaining a safe-mode retry.
function mobileLoss(reason){
 if(reloading||document.getElementById('startupError'))return
 const progress=document.getElementById('loadPct')?.textContent
 const phase=started?'running':progress?'loading '+progress:'first frame'
 failure=brief('GFX-03 '+phase+' · '+globalThis.__CAMPUS_TIER__+' · '+document.visibilityState+' · '+Math.round(performance.now())+'ms · '+reason)
 if(!previousLoss&&!previousFailure&&navigator.onLine){
  try{
   sessionStorage.setItem(lossKey,failure)
   reloading=sessionStorage.getItem(lossKey)===failure
  }catch{}
 }
 showStartupError(false,false,'GFX-03')
 if(reloading)setTimeout(()=>location.reload(),2000)
}
function interrupted(event){
 event.preventDefault()
 // 手机上传贴图后会丢弃原数据，单纯恢复上下文不能重建完整画面。
 if(mobile)return mobileLoss(event.statusMessage||'webglcontextlost')
 showStartupError(false,false,'GFX-02')
 clearTimeout(recoveryTimer)
 recoveryTimer=setTimeout(()=>{
  const message=document.querySelector('#startupError[data-code="GFX-02"] p')
  if(message)message.textContent=copy[document.documentElement.lang][5]
 },8000)
}
view.addEventListener('webglcontextlost',interrupted)
view.addEventListener('webglcontextrestored',()=>{
 clearTimeout(recoveryTimer)
 const overlay=document.querySelector('#startupError[data-code="GFX-02"]')
 if(overlay){
  overlay.remove()
  for(const el of document.querySelectorAll('#loading,#hud,#view'))el.inert=false
 }
})
window.addEventListener('campus-render-error',event=>{
 const error=event.detail
 if(['GFX-07','GFX-08'].includes(error?.campusCode))graphicsError(error.campusCode,error)
 else if(mobile&&gl?.isContextLost())mobileLoss(error)
 else showStartupError(false,false,'GFX-03')
})
if(!supported){
 const current=gl?'ZIP-01':legacyStatus==='true'?'GFX-05':legacyStatus==='false'?'GFX-06':'GFX-01'
 if(firstCode&&!gl)attempts.push('Safe mode: '+current)
 showStartupError(!gl,typeof DecompressionStream==='undefined',!gl&&firstCode||current)
}else{
 const heartbeat=setInterval(progressHint,1000)
 globalThis.__campusProgress=()=>{lastProgress=performance.now()}
 const controller=new AbortController()
 const timeout=setTimeout(()=>controller.abort(),60000)
 let phase='NET-01'
 try{
  const response=await fetch(astc&&mobile?'assets.astc.json':'assets.webp.json',{signal:controller.signal})
  if(!response.ok)throw Error('Manifest: '+response.status)
  globalThis.__ASSETS__=await response.json()
  clearTimeout(timeout)
  globalThis.__campusProgress()
  phase='APP-01'
  await import("./assets/campus-wardrobe.js")
 }catch(error){
  console.error(error)
  const code=phase==='NET-01'?phase:error?.campusCode || (/webgl/i.test(error?.message)?'GFX-03':/failed to fetch|importing a module/i.test(error?.message)?'NET-02':phase)
  if(['GFX-04','GFX-07','GFX-08'].includes(code))graphicsError(code,error)
  else if(mobile&&code==='GFX-03'&&gl?.isContextLost())mobileLoss(error)
  else showStartupError(false,false,code)
 }finally{
  clearTimeout(timeout)
  clearInterval(heartbeat)
  delete globalThis.__campusProgress
 }
}

// This screen must work before the application, fonts or asset manifests load.
function showStartupError(graphics, compression, code) {
 const previous=document.getElementById('startupError')
 if(reloading&&code!=='GFX-03')return
 if(previous && previous.dataset.code!=='GFX-02')return
 previous?.remove()
 let lang=/[?#&]lang=([\w-]+)/i.exec(location.search+location.hash)?.[1]
 try { lang ||= localStorage.getItem('hasunosora_lang') } catch {}
 lang ||= navigator.language
 const key=(mobile||code==='GFX-02'||code==='GFX-03')?document.documentElement.lang:/^(tw|zh[-_](hant|tw|hk|mo))/i.test(lang)?'zh-Hant':/^zh/i.test(lang)?'zh-CN':/^ja/i.test(lang)?'ja':'en'
 document.documentElement.lang=key
 const chromium=!mobile && /(?:Chrome|Edg)\//.test(navigator.userAgent)
 const [title,graphicsTitle,zipTitle,desktop,other,zip,network,retry]={
  'zh-CN':['暂时无法进入校园','无法启动 3D 画面','浏览器缺少解压功能','请在「设置 → 系统」中开启图形加速，重启浏览器。\n如果已开启，请尝试其他浏览器。','请重启浏览器后再试。如果仍无法进入，请更新浏览器或换用支持 WebGL 2 的浏览器。','请更新浏览器，或使用最新版的 Chrome、Edge 或 Safari 打开校园。','校园资源加载失败。请检查网络连接，再试一次。','重新加载'],
  'zh-Hant':['暫時無法進入校園','無法啟動 3D 畫面','瀏覽器缺少解壓縮功能','請到瀏覽器的「設定 → 系統」開啟圖形加速，然後重新啟動瀏覽器。若已開啟，請試試其他瀏覽器。','請重新啟動瀏覽器。若仍無法進入，請更新瀏覽器或改用支援 WebGL 2 的瀏覽器。','請更新瀏覽器，或使用最新版的 Chrome、Edge 或 Safari 開啟校園。','無法載入校園資源。請檢查網路連線後再試一次。','重新載入'],
  ja:['キャンパスに入れませんでした','3D 画面を表示できません','データを展開できません','ブラウザの「設定 → システム」でグラフィック アクセラレーションを有効にし、ブラウザを再起動してください。有効な場合は別のブラウザでお試しください。','ブラウザを再起動してください。改善しない場合は、ブラウザを更新するか、WebGL 2 対応のブラウザでお試しください。','ブラウザを更新するか、最新版の Chrome、Edge、Safari でお試しください。','読み込みに失敗しました。通信環境を確認して、もう一度お試しください。','再読み込み'],
  en:['Unable to enter the campus','3D graphics unavailable','Browser decompression unavailable','In your browser, open Settings → System, enable graphics acceleration and restart. If already enabled, try another browser.','Restart your browser. If the problem persists, update it or try a browser that supports WebGL 2.','Update your browser or use the latest Chrome, Edge or Safari.','Unable to load campus resources. Check your connection and try again.','Reload']
 }[key]
 const page=document.createElement('main')
 page.id='startupError'
 page.dataset.code=code
 page.setAttribute('role','alert')
 const words=copy[key]
 const style=document.createElement('style')
 style.textContent=`
 #startupError{position:fixed;inset:0;z-index:200;height:100%;overflow:auto;display:flex;background:#f3f9f1;color:#1f4a3d;padding:calc(24px + var(--sat)) calc(24px + var(--sar)) calc(24px + var(--sab)) calc(24px + var(--sal));font:400 16px/1.8 system-ui,sans-serif;text-align:center;user-select:text;-webkit-user-select:text}
 #startupError details{margin-top:14px;font:14px/1.6 system-ui,sans-serif;color:#426458}
 #startupError .report{background:#d8ece2;color:#19553b;margin:12px auto 0;display:block}
 #startupError textarea{width:100%;font:inherit;color:inherit;background:white;border:1px solid #90b3a1;border-radius:12px;padding:10px;margin-top:12px;box-sizing:border-box}
 #startupError button:disabled{opacity:.65}
 #startupError summary{cursor:pointer}
 #startupError pre{white-space:pre-wrap;overflow-wrap:anywhere;user-select:all;-webkit-user-select:all}
 #startupError details button{font-size:14px;margin:8px;padding:6px 18px;background:#d8ece2;color:#19553b}
 #startupError:lang(zh-CN){font-family:"PingFang SC","Microsoft YaHei UI","Microsoft YaHei","Noto Sans CJK SC",sans-serif}
 #startupError:lang(zh-Hant){font-family:"PingFang TC","Microsoft JhengHei UI","Noto Sans CJK TC",sans-serif}
 #startupError:lang(ja){font-family:"Hiragino Sans","Yu Gothic UI","Meiryo",sans-serif}
 #startupError section{width:100%;max-width:28em;margin:auto}
 #startupError svg{width:62px;display:block;margin:0 auto 18px}
 #startupError h1{font-size:clamp(21px,4vw,26px);line-height:1.4;margin:0;font-weight:700}
 #startupError p{margin:14px auto 0;color:#426458;white-space:pre-line;text-wrap:balance}
 #startupError small{display:block;margin-top:12px;font-size:13px;color:#526f64;overflow-wrap:anywhere}
 #startupError button{margin-top:24px;padding:9px 32px;border-radius:30px;background:#267656;color:white;font-weight:600}
 @media(max-height:440px){#startupError{padding-block:12px;font-size:14px;line-height:1.5}#startupError section{max-width:36em}#startupError svg{width:40px;margin-bottom:10px}#startupError button{margin-top:14px}#startupError p{margin-top:8px}}
 `
 style.id='startupErrorStyle'
 if(!document.getElementById(style.id))document.head.append(style)
 const panel=document.createElement('section')
 if(flower)panel.append(flower.cloneNode(true))
 const add=(tag,text)=>{const el=document.createElement(tag);el.textContent=text;panel.append(el);return el}
 add('h1',code==='GFX-02'||code==='GFX-03'?words[3]:graphics===compression?title:graphics?graphicsTitle:zipTitle)
 if(graphics&&!compression){
  const gpuPage=/Edg\//.test(navigator.userAgent)?'edge://gpu':'chrome://gpu'
  const hint={
   'zh-CN':'无法启动 WebGL 2。请关闭其他 3D 页面后重试。',
   'zh-Hant':'無法啟動 WebGL 2。請關閉其他 3D 頁面後再試。',
   ja:'WebGL 2 を起動できませんでした。他の 3D ページを閉じて再試行してください。',
   en:'WebGL 2 failed to start. Close other 3D tabs and try again.'
  }[key]
  const messages={
   'zh-CN':['仅检测到 WebGL 1。校园需要 WebGL 2，请更新显卡驱动或换用其他浏览器。','浏览器无法启动 WebGL 1 或 2。请检查浏览器是否允许网页使用 3D 图形。','图形渲染器启动失败。请重启浏览器或更新显卡驱动。','着色器编译失败。请更新浏览器或显卡驱动。','图形资源分配失败。请关闭其他游戏和 3D 页面后重试。'],
   'zh-Hant':['僅偵測到 WebGL 1。校園需要 WebGL 2，請更新顯示卡驅動程式或換用其他瀏覽器。','無法啟動 WebGL 1 或 2。請確認瀏覽器允許網頁使用 3D 圖形。','無法啟動繪圖引擎。請重新啟動瀏覽器或更新顯示卡驅動程式。','著色器編譯失敗。請更新瀏覽器或顯示卡驅動程式。','無法配置繪圖資源。請關閉其他遊戲和 3D 頁面後再試。'],
   ja:['WebGL 1 のみ利用できます。WebGL 2 が必要です。ドライバーを更新するか、別のブラウザをお試しください。','WebGL 1 と 2 が利用できません。ブラウザの 3D 設定をご確認ください。','描画を開始できません。ブラウザの再起動かドライバーの更新をお試しください。','シェーダーのコンパイルに失敗しました。ブラウザやドライバーを更新してください。','描画用のメモリを確保できません。他のゲームや 3D ページを閉じて再試行してください。'],
   en:['Only WebGL 1 is available. The campus requires WebGL 2. Update your graphics driver or try another browser.','WebGL 1 and 2 are unavailable. Check that your browser allows 3D graphics.','Renderer startup failed. Restart your browser or update your graphics driver.','Shader compilation failed. Update your browser or graphics driver.','Unable to allocate graphics resources. Close other games and 3D tabs and retry.']
  }[key]
  const message=messages[['GFX-05','GFX-06','GFX-04','GFX-07','GFX-08'].indexOf(code)]
  if(message)add('p',message)
  else if(!gl)add('p',hint)
  if(code==='GFX-06'||!message)add('p',chromium?desktop:other)
  if(chromium)add('small',gpuPage+' → Graphics Feature Status → WebGL')
 }
 if(compression)add('p',zip)
 if(!graphics&&!compression)add('p',(code==='GFX-02'||reloading)?words[4]:code==='GFX-03'?words[5]:!navigator.onLine?words[2]:code.startsWith('NET')?network:words[6])
 else if(compression)add('small',[graphics&&'WebGL 2',compression&&'DecompressionStream'].filter(Boolean).join(' · '))
 if(!reloading)add('button',retry).onclick=()=>location.reload()
 const details=add('details','')
 const summary=document.createElement('summary'),button=document.createElement('button'),info=document.createElement('pre')
 summary.textContent=words[7]
 info.textContent=['蓮を散歩 1.0.6 · '+code,
  'WebGL2RenderingContext: '+(typeof WebGL2RenderingContext!=='undefined'),
  ...attempts.map((line,i)=>'#'+(i+1)+' '+line),
  ...(!gl?['WebGL 1 probe: '+legacyStatus]:['Context lost: '+gl.isContextLost()]),
  ...(previousLoss?['Previous attempt: '+previousLoss]:[]),
  ...(failure?['Graphics: '+failure]:[]),
  'WebGL 2: '+!!gl+' · DecompressionStream: '+(typeof DecompressionStream!=='undefined'),'Online: '+navigator.onLine+' · '+key,navigator.userAgent].join('\n')
 button.textContent=words[8]
 button.onclick=async()=>{try{await navigator.clipboard.writeText(info.textContent);button.textContent=words[9]}catch{button.textContent=words[10]}}
 details.append(summary,button,info)
 if(!reloading&&code!=='GFX-02')feedback(panel,details,info.textContent,key)
 page.append(panel)
 document.body.append(page)
 for(const el of document.querySelectorAll('#loading,#hud,#view'))el.inert=true
}

function feedback(panel,details,diagnostic,key){
 const [label,notice,placeholder,confirm,sending,ok,busy,failed]={
  'zh-CN':['向开发者反馈','确认后将发送下方诊断信息（含浏览器和系统信息）及补充说明，保存约 90 天。请勿填写个人信息。','可选，出错前做了什么？','确认发送','发送中…','已收到反馈，谢谢！','提交较频繁，请稍后再试。','发送失败，请稍后重试或复制诊断信息。'],
  'zh-Hant':['向開發者回報','確認後將傳送下方診斷資訊（含瀏覽器和系統資訊）與補充說明，保存約 90 天。請勿填寫個人資訊。','選填，出錯前做了什麼？','確認傳送','傳送中…','已收到回報，謝謝！','提交頻繁，請稍後再試。','傳送失敗，請稍後再試或複製診斷資訊。'],
  ja:['開発者に報告','送信すると、下の診断情報（ブラウザ・OS 情報を含む）とコメントが約90日間保存されます。個人情報は入力しないでください。','直前の操作など（任意）','送信する','送信中…','ご報告ありがとうございます。','しばらく待ってからお試しください。','送信できませんでした。再試行するか、診断情報をコピーしてください。'],
  en:['Report a problem','Sending shares the diagnostics below (including browser and OS) and your note for about 90 days. Omit personal information.','What happened? (optional)','Confirm and send','Sending…','Report received. Thank you!','Too many reports. Please try later.','Could not send. Try again or copy diagnostics.']
 }[key]
 const open=document.createElement('button'),box=document.createElement('div')
 open.className='report';open.textContent=label;open.setAttribute('aria-expanded','false')
 const hint=document.createElement('small'),note=document.createElement('textarea'),send=document.createElement('button'),status=document.createElement('small')
 hint.textContent=notice;note.rows=2;note.maxLength=500;note.placeholder=placeholder;note.setAttribute('aria-label',placeholder)
 send.textContent=confirm;status.setAttribute('role','status')
 box.hidden=true;box.append(hint,note,send,status)
 panel.insertBefore(open,details);panel.insertBefore(box,details)
 open.onclick=()=>{
  box.hidden=!box.hidden;open.setAttribute('aria-expanded',String(!box.hidden))
  details.open=!box.hidden
  if(!box.hidden)open.scrollIntoView({block:'start'})
 }
 send.onclick=async()=>{
  if(send.disabled)return
  send.disabled=note.disabled=open.disabled=true
  status.textContent=sending
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),10000)
  try{
   const response=await fetch('/api/feedback',{method:'POST',redirect:'error',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({diagnostic,note:note.value}),signal:controller.signal})
   if(response.status===204){
    status.textContent=ok;send.hidden=note.hidden=hint.hidden=true
    open.remove()
    return
   }
   status.textContent=response.status===429?busy:failed
  }catch{status.textContent=failed}
  finally{
   clearTimeout(timer)
   if(!send.hidden)send.disabled=note.disabled=open.disabled=false
  }
 }
}
