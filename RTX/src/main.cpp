#include <windows.h>
#include <shlwapi.h>
#include <wrl.h>
#include <wincrypt.h>
#include <filesystem>
#include <string>
#include <sstream>
#include <fstream>
#include <stdexcept>
#include <vector>
#include <algorithm>
#include <unordered_set>
#include <chrono>
#include <atomic>
#include <thread>
#include <mutex>
#include <condition_variable>
#include "WebView2.h"
using namespace Microsoft::WRL;
namespace fs=std::filesystem;
using std::string;
using std::wstring;
fs::path root,profile,evidence;
std::ofstream logfile;
bool test=false;
HWND window=nullptr;
std::string utf8(const wstring& w){
 int n=WideCharToMultiByte(CP_UTF8,0,w.data(),(int)w.size(),nullptr,0,nullptr,nullptr);string s(n,0);
 WideCharToMultiByte(CP_UTF8,0,w.data(),(int)w.size(),s.data(),n,nullptr,nullptr);return s;
}
string hexcode(UINT i){std::ostringstream z;z<<"0x"<<std::hex<<i;return z.str();}
void logline(const string& s){
 static auto start=GetTickCount64();
 static std::mutex guard;
 std::lock_guard<std::mutex> lock(guard);
 logfile<<(GetTickCount64()-start)<<" ms  "<<s<<std::endl;
}
void check(HRESULT hr){if(FAILED(hr))throw std::runtime_error("HRESULT "+hexcode(hr));}
string readfile(const fs::path& f){
 std::ifstream in(f,std::ios::binary);if(!in)throw std::runtime_error("Missing "+f.u8string());
 return {std::istreambuf_iterator<char>(in),std::istreambuf_iterator<char>()};
}
#include <d3d12.h>
#include "texture-input.h"
#include "renderer.h"
Renderer *graphics=nullptr;
ComPtr<ICoreWebView2Environment> env;
ComPtr<ICoreWebView2Controller> controller;
ComPtr<ICoreWebView2> web;
ComPtr<ICoreWebView2SharedBuffer> shared;
BYTE *memory=nullptr;
std::unordered_set<string> files;
constexpr wchar_t address[]=L"https://hasu.local/";
void fail(string why){
 logline(why);if(!test)MessageBoxA(window,why.c_str(),"HasuCampus RTX",MB_ICONERROR);
 PostMessage(window,WM_CLOSE,0,0);
}
void patch(string& src,const string& search,const string& replacement){
 auto i=src.find(search);
 if(i==string::npos||src.find(search,i+1)!=string::npos)throw std::runtime_error("Version mismatch at "+search);
 src.replace(i,search.length(),replacement);
}
void integrate(string& src){
 src.insert(0,"import {processAsset as nativeAssetJob,previewAsset as hintWalkAsset,trimPreviews as clearWalkAssets} from \"./kanazawa/jobs.js\";\nimport {waterBounds as makeNativeWaterBounds} from \"./kanazawa/visibility.js\";\nimport {makeLightRig as makeNativeRig} from \"./kanazawa/lighting.js\";\n");
 // Keep the distributed campus bundle immutable. Only packets emitted by
 // the local scene loader opt into adjacent indexed draws.
 patch(src,"Ve,Pi,oe,zo,en,Bn},dest);","Ve,Pi,oe,zo,en,Bn,fastDraw:Ve.extensions.has('WEBGL_multi_draw')},dest);");
 patch(src,"caption:tripCaption,visit:tripGo","caption:tripCaption,visit:tripGo,preview:id=>campusRTX.walks.preview(id),prime:()=>campusRTX.walks.prime()");
 patch(src,"park=make({","park=campusRTX.walks.take(dest)??make({");
 patch(src,"await park.load();","await campusRTX.walks.load(park);");
 patch(src,"previous.dispose();","campusRTX.walks.keep(previous);");
 patch(src,"kanazawa.dispose();kanazawa=null;","campusRTX.walks.keep(kanazawa);kanazawa=null;");
 // Reuse the campus renderer's resize path. Only drop temporary camera
 // targets, never the light maps, exposure, shadows, or scene objects.
 patch(src,"function C(P,Y){for(let it of[b,v,w,M,T,...S,..._])it?.dispose();",
   "function releaseView(){if(!b)return false;for(let it of[b,v,w,M,T,...S,..._])it?.dispose();b=v=w=M=T=null;S=[];_=[];return true}function C(P,Y){releaseView();");
 // Invalidate both campus shadow maps after a context reset. Rebuild
 // lazily in the campus pass with the actual interpolated lighting.
 patch(src,"function N(P,Y,ot=null){",
   "let farDirty=false;function N(P,Y,ot=null){if(farDirty){g(c,h,new X(8,-6,12),420,Wt.uFarM.value,false);farDirty=false;}");
 patch(src,"return{render:N,still(){V=0},get raw(){return b.texture}",
   "return{releaseView,resetShadows(){this.refresh();farDirty=true},render:N,still(){V=0},get raw(){return b.texture}");
 patch(src,"b5=n,Hv()&&(me=!0)","b5=n,campusRTX.walks.trimRooms()&&(me=!0)");
 patch(src,"return createImageBitmap(l,Object.assign(s.options,", "return campusRTX.staticMaps.decode(l,Object.assign(s.options,");
 patch(src,"let i=await createImageBitmap(n instanceof Blob?", "let i=await campusRTX.staticMaps.decode(n instanceof Blob?");
 patch(src,R"JS(Pi.addEventListener("webglcontextrestored",()=>{eu&&ns)JS",
   R"JS(Pi.addEventListener("webglcontextrestored",async()=>{if(!await campusRTX.staticMaps.restore()||Ve?.getContext().isContextLost())return;es?.resetShadows();eu&&ns)JS");
 // These baked room and window textures are reference-counted by the
 // game. Release their restoration records on their own dispose event.
 patch(src,"i.userData.bytes=Em(i),la(i.userData.bytes),fr(i)",
   "i.userData.bytes=Em(i),la(i.userData.bytes),campusRTX.staticMaps.room(fr(i))");
 patch(src,"m.userData.bytes=Em(m),la(m.userData.bytes),fr(m),d[g]=m",
   "m.userData.bytes=Em(m),la(m.userData.bytes),campusRTX.staticMaps.room(fr(m)),d[g]=m");
 patch(src,"let Et=vt.isScene===!0?vt.overrideMaterial:null;for(let yt=0,zt=j.length;",
   "let Et=vt.isScene===!0?vt.overrideMaterial:null;if(!Et&&j.length>10)campusRTX.warmList(j,vt,Tt,ne);if(vt.userData?.localLighting&&campusRTX.multiDraw(j,vt,Tt,hl,Et))return;for(let yt=0,zt=j.length;");
 patch(src,"if(yt.isBatchedMesh)if(yt._multiDrawInstances",
   "if(Tt.userData.drawPacket){let packet=Tt.userData.drawPacket;Ie.renderMultiDraw(packet.starts,packet.counts,packet.n)}else if(yt.isBatchedMesh)if(yt._multiDrawInstances");
 patch(src,"(await Promise.all(t.map(i=>ai(n(i),!1,!1)))).map(RE)",
   "await Promise.all(t.map(i=>ai(n(i),!1,!1).then(campusRTX.foliage)))");
 // Keep authoring, RNG order, scene attachment and resource formats intact.
 // Overlap independent local reads / decodes with the preceding CPU stage.
 patch(src,R"JS(Ce=new Int16Array(await dn("heights")),al=new Int16Array(await dn("terrain")),li=new Uint8Array(await dn("cover")),cl=new Int16Array(await dn("land")),J8=new Int16Array(await dn("forest")))JS",
   R"JS([Ce,al,li,cl,J8]=await Promise.all(["heights","terrain","cover","land","forest"].map(async k=>new (k==="cover"?Uint8Array:Int16Array)(await dn(k)))))JS");
 patch(src,R"JS(let n=(await new md().register(Uv(an)).parseAsync((await an("model")).buffer,"")).scene)JS",
   R"JS(const nativeBoot=campusRTX.prepareAssets();let n=(await new md().register(Uv(an)).parseAsync((await nativeBoot.take("model")).buffer,"")).scene)JS");
 for(const auto* name:{"deck","tower","school","cafe","stage-mesh","live","gate-logo","props","flora"}){
  const string arg=string("(\"")+name+"\")";
  patch(src,"await dn"+arg,"await nativeBoot.take"+arg);
 }
 patch(src,"let o=await gb(ye,n,Ce,dn)","let o=await gb(ye,n,Ce,nativeBoot.take)");
 patch(src,"let a=await tb(an);","let a=await nativeBoot.take('leafMaps');");
 patch(src,"let c=await Kb(an),l=await Zb","let c=await nativeBoot.take('stageMaps'),l=await Zb");
 patch(src,"let h=await Promise.all([\"clouds\",\"streaks\",\"forest\",\"edge\"].map","nativeBoot.land();let h=await Promise.all([\"clouds\",\"streaks\",\"forest\",\"edge\"].map");
 for(const auto* name:{"road-asphalt","road-walk","road-wall","road-bus","emblem","signs","info","gate-art"}){
  const string item=string("await ai(an(\"")+name+"\"),!0,";
  const bool repeat=string(name).rfind("road-",0)==0&&string(name)!="road-bus";
  patch(src,item+(repeat?"!0)":"!1)"),string("await nativeBoot.take(\"")+name+"\")");
 }
 patch(src,"Dc(),Am(ye,()=>!1),Pa(\"\\u8349\")","Dc(),Am(ye,()=>!1),nativeBoot.close(),Pa(\"\\u8349\")");
 patch(src,"Xf=(n,t,e)=>{let i=!1;for(let o=0,s=n.length-1;o<n.length;s=o++){let[r,a]=n[o],[c,l]=n[s];",
   "Xf=(n,t,e)=>{let i=!1;for(let o=0,s=n.length-1;o<n.length;s=o++){let r=n[o][0],a=n[o][1],c=n[s][0],l=n[s][1];");
 // The original cache refresh picks up multi-material actors. The old pass
 // leaves red depth materials installed if a mesh has no userData.depth.
 patch(src,R"JS(let F=[];for(let J of d){let O=J.material.userData.depth;F.push(J.material,J.visible,J.layers.mask),J.layers.mask=1,!O||J.userData.noShadow||nt&&J.userData.far?J.visible=!1:(O.colorWrite=nt&&e.high,J.material=O)}let D=t.background;t.background=null,Wt.uLod.value=nt?0:1,s.setRenderTarget(P),s.clear(),s.render(t,Y),s.setRenderTarget(null),Wt.uLod.value=0,t.background=D,d.forEach((J,O)=>{J.material=F[O*3],J.visible=F[O*3+1],J.layers.mask=F[O*3+2]}),at.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse))JS",
       "campusRTX.shadowPass(d,t,s,P,Y,nt,e.high);at.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse)");
 patch(src,"n8(i,p),Me().sceneStates[p]","campusRTX.stageFloor(i,p),Me().sceneStates[p]");
 patch(src,"co.set(co.state()+1),me=!0,es.refresh();","co.set(co.state()+1),me=!0,es.refresh(),campusRTX.stageChanged();");
 patch(src,"function $b(n){let i=new Float32Array(614400)","function $b(n){campusRTX.lamps(n);let i=new Float32Array(614400)");
 patch(src,"function C2(){return playerRender(renderWorld)}","function C2(){return playerRender(()=>campusRTX.draw(renderWorld))}");
 patch(src,"...Zt.on?{depthTexture:new xs(c.x,c.y,$i)}:{}","depthTexture:new xs(c.x,c.y,$i)");
 // Store lake / stream IDs in the unused alpha of the opaque G6 material.
 // This inherits the game's fragment clipping, including the stream bed cutout.
 patch(src,"outColor=vec4(fog(o+add,wp),1.);","outColor=vec4(fog(o+add,wp),k==11?37./255.:k==19?109./255.:1.);");
 patch(src,".28*pow(s,18.)+1.6*pow(s,240.)",".22*pow(s,18.)+.28*pow(s,84.)");
 patch(src,"add+=uGlow*pow(max(dot(r,uSunDir),0.),160.)*.9*(1.-night);","add+=uGlow*pow(max(dot(r,uSunDir),0.),70.)*.18*(1.-night);");
 patch(src,"let it=b.depthTexture;if(k)","let it=b.depthTexture;if(!ot)campusRTX.record(t,it,b.texture);if(k)");
 patch(src,"n.render(t,e),Cf.uniforms.src.value=l.texture","n.render(t,e),!a&&campusRTX.record(t,l.depthTexture),Cf.uniforms.src.value=l.texture");
 patch(src,"Ve.setPixelRatio(r),Ve.setSize(e,i,!1),oe.aspect=e/i","campusRTX.size(Ve,e,i,r),oe.aspect=e/i");
 patch(src,"await co().catch(n=>",string("\nconst campusRTX=(function(test){\n")+readfile("bridge.js")+"\n})("+(test?"true":"false")+");\nawait co().catch(n=>");
}
void resource(ICoreWebView2WebResourceRequestedEventArgs* args){
 ComPtr<ICoreWebView2WebResourceRequest> req;check(args->get_Request(&req));
 LPWSTR raw=nullptr;check(req->get_Uri(&raw));wstring url(raw);CoTaskMemFree(raw);
 string name;if(url.find(address)==0)name=utf8(url.substr(wcslen(address)));
 name=name.substr(0,name.find_first_of("?#"));
 if(name=="assets.astc.json")name="assets.webp.json";
 ComPtr<IStream> stream;
 wstring type=L"application/octet-stream";
 if(files.count(name)&&name.find("..")==string::npos&&name.find(':')==string::npos&&name.find('\\')==string::npos&&name.front()!='/'){
  auto path=root/fs::u8path(name);auto ext=path.extension().string();
  if(ext==".html")type=L"text/html; charset=utf-8";
  if(ext==".js")type=L"text/javascript; charset=utf-8";
  if(ext==".json"||ext==".webmanifest")type=L"application/json";
  if(ext==".png")type=L"image/png";
  if(ext==".webp")type=L"image/webp";
  if(ext==".ogg")type=L"audio/ogg";
  if(ext==".mp3")type=L"audio/mpeg";
  if(ext==".woff2")type=L"font/woff2";
  if(ext==".wasm")type=L"application/wasm";
  if(name=="assets/campus-wardrobe.js"||name=="index.html"){
   auto src=readfile(path);
   if(name=="index.html"){
    patch(src,"<body>",R"JS(<body><script>
    const toLog=(s)=>chrome.webview.postMessage("log:"+String(s).slice(0,1500));
    addEventListener("error",e=>toLog(e.message+" "+e.filename+" "+e.lineno+" "+e.error?.stack));
    addEventListener("unhandledrejection",e=>toLog(String(e.reason)+" "+e.reason?.stack));
    const oldErr=console.error;console.error=(...v)=>{toLog(v.map(x=>x?.stack||String(x)).join(" "));oldErr(...v)};
    </script>)JS");
   }else{
    try{integrate(src);logline("In-memory bridge ready");}
    catch(std::exception& e){logline(e.what());src=readfile(path);SetWindowText(window,L"HasuCampus  |  原版 · 渲染模块版本不匹配");}
   }
   stream.Attach(SHCreateMemStream((const BYTE*)src.data(),(UINT)src.size()));
  }else SHCreateStreamOnFileEx(path.c_str(),STGM_READ|STGM_SHARE_DENY_NONE,FILE_ATTRIBUTE_NORMAL,FALSE,nullptr,&stream);
 }
 if(!stream&&test)logline("404 "+name.substr(0,120));
 ComPtr<ICoreWebView2WebResourceResponse> res;
 wstring headers=L"Cache-Control: no-store\r\nContent-Type: "+type;
 check(env->CreateWebResourceResponse(stream.Get(),stream?200:404,stream?L"OK":L"Not Found",headers.c_str(),&res));
 check(args->put_Response(res.Get()));
}
void snapshot(const string& msg){
 auto stop=msg.find(',',5);auto label=msg.substr(5,stop-5);
 if(stop==string::npos||label.empty()||label.size()>64||label.find_first_not_of("abcdefghijklmnopqrstuvwxyz0123456789-_")!=string::npos)return;
 auto b64=msg.substr(stop+1);
 DWORD n=(DWORD)b64.length();std::vector<BYTE> data(n);
 if(CryptStringToBinaryA(b64.data(),n,CRYPT_STRING_BASE64,data.data(),&n,nullptr,nullptr)){
  std::ofstream out(evidence/(label+".png"),std::ios::binary);out.write((char*)data.data(),n);logline("Captured "+label);
 }
}
// SharedBuffer ownership moves from JS to a single render worker on "frame"
// and back on completion. WebView COM calls stay on the window's STA.
struct FrameWorker {
 static bool preferTexture(){
  const auto mode=_wgetenv(L"HASU_TRANSFER");
  return !mode||!_wcsicmp(mode,L"auto")||!_wcsicmp(mode,L"texture");
 }
 static bool inspectTexture(){
  const auto mode=_wgetenv(L"HASU_TRANSFER");
  return test&&mode&&!_wcsicmp(mode,L"texture");
 }
 enum Result { webgl=0,native=1,stale=2,dropDLSS=3,disableDXR=4,retry=5,dropTexture=6 };
 std::mutex mutex;
 std::condition_variable event;
 std::thread thread;
 BYTE* job=nullptr;
 unsigned serial=0,document=0,jobDocument=0;
 bool closing=false;
 std::atomic<bool> occupied{false},online{false};
 bool activePage=false,pendingReady=false;
 TextureInput textures;
 Pair pair;
 static constexpr UINT timeoutMs=1800;
 ULONGLONG since=0;
 UINT waiting=0;
 bool tried=false,retriedTexture=false;
 void cancelInput(bool reply){
  if(!waiting)return;
  // A late plane from this pair can no longer belong to a live request.
  textures.consumed=std::max(textures.consumed,waiting);
  waiting=0;KillTimer(window,1);
  if(reply&&web&&activePage)web->PostWebMessageAsString(L"dropped");
 }
 void textureReady(){
  if(!waiting||!activePage)return;
  if(!textures.enabled){
   cancelInput(false);
   web->PostWebMessageAsString(L"textureOff");return;
  }
  auto p=textures.take(waiting);
  if(p){
   retriedTexture=false;
   cancelInput(false);post(memory,std::move(p));
  }
 }
 void timeout(){
  if(!waiting||GetTickCount64()-since<timeoutMs)return;
  // A cold ANGLE compile may delay one plane across a scene cut. Request
  // a fresh pair instead of disabling the stream for the entire session.
  // Do not extend the wait repeatedly when the stream really is gone.
  if(!retriedTexture&&textures.enabled&&activePage&&web){
   retriedTexture=true;
   logline("Late texture pair, requesting one fresh frame");
   cancelInput(true);return;
  }
  textures.disable("Missing texture");textureReady();
 }
 void request(){
  UINT stamp=reinterpret_cast<UINT*>(memory)[257];
  if(occupied||waiting)return;
  if(!stamp){post(memory);return;}
  waiting=stamp;
  textureReady();
  if(waiting){
   since=GetTickCount64();
   if(!SetTimer(window,1,timeoutMs,nullptr)){
    textures.disable("Cannot arm frame timeout");textureReady();
   }
  }
 }
 void navigating(){
  cancelInput(false);
  retriedTexture=false;
  textures.reset();
  ++graphics->epoch;++document;activePage=false;pendingReady=false;
 }
 void readyForScript(){
  if(!online.load()||occupied){pendingReady=true;return;}
  pendingReady=false;
  if(!graphics->ready){web->PostWebMessageAsString(L"off");return;}
  if(!shared){
   ComPtr<ICoreWebView2Environment12> e;check(env.As(&e));
   const auto flag=_wgetenv(L"HASU_UPLOAD");
   const bool useShared=graphics->surface.enabled&&!(flag&&!_wcsicmp(flag,L"staging"));
   // Base layout 0..32 MiB input, 32..48 presentation fallback, 48..256
   // static geometry. Reserve a second input bank only for direct output.
   const bool twoBanks=useShared&&SUCCEEDED(e->CreateSharedBuffer(SHARED+OUT_OFFSET,&shared));
   if(!twoBanks)check(e->CreateSharedBuffer(SHARED,&shared));
   check(shared->get_Buffer(&memory));
   graphics->mapOnFirstJob=twoBanks;
   reinterpret_cast<UINT*>(memory)[1023]=0;
  }
  // A new document needs its own sharedbufferreceived event even when
  // the host survived a WebView reload. Never hand over a worker-owned buffer.
  ComPtr<ICoreWebView2_17> out;check(web.As(&out));
  const auto inputMode=_wgetenv(L"HASU_TRANSFER");
  const bool forcePBO=inputMode&&!_wcsicmp(inputMode,L"pbo");
  // Test-only readback can inspect the same texture input as direct output.
  const bool useTexture=(graphics->surface.enabled&&preferTexture())||inspectTexture();
  if(!tried&&useTexture&&graphics->lightGPU&&graphics->resolveGPU){
   tried=true;
   try{
    textures.init(env.Get(),graphics->dev.Get(),[this](){textureReady();});
    logline("Texture streams ready");
   }catch(const std::exception& e){textures.close();logline(string("Texture input unavailable: ")+e.what());}
  }
  const auto data=wstring(L"{\"mode\":")+(graphics->capable?L"3":L"1")+
    L",\"texturePage\":"+std::to_wstring(textures.enabled?textures.page:0)+
    L",\"asyncInput\":"+(forcePBO?L"false":L"true")+
    L",\"direct\":"+(graphics->surface.enabled?L"true}":L"false}");
  check(out->PostSharedBufferToScript(shared.Get(),COREWEBVIEW2_SHARED_BUFFER_ACCESS_READ_WRITE,data.c_str()));
  activePage=true;
 }
 void start(){
  thread=std::thread([this](){
   HRESULT apartment=CoInitializeEx(nullptr,COINIT_MULTITHREADED);
   auto& gpu=*graphics;
   // WebView2 creates its controller while DXR, pipelines and NGX start up.
   // Publish the buffer only after both the page and renderer are ready.
   try{gpu.init(profile);}catch(const std::exception& e){logline(e.what());}
   online.store(true);
   PostMessage(window,WM_APP+3,0,0);
   bool retriedBuild=false;
   for(;;){
    BYTE* src;Pair current;
    {
     std::unique_lock<std::mutex> lk(mutex);
     event.wait(lk,[this]{return closing||job;});
     if(closing)break;
     current=std::move(pair);src=job;job=nullptr;gpu.jobEpoch=serial;gpu.document=jobDocument;
    }
    Result code=webgl;
    bool building=false;
    try{
     if(gpu.mapOnFirstJob)gpu.connectUpload(src);
     const auto* head=reinterpret_cast<const UINT*>(src);
     bool available=true;
     if(head[226]){
      building=true;
      available=gpu.build(src,Renderer::sceneIndex(head));
      building=false;retriedBuild=false;
     }
     if(available&&!gpu.stale())gpu.draw(src,current);
     code=gpu.stale()?stale:!available?retry:!gpu.direct?webgl:gpu.surface.enabled?native:retry;
    }catch(const Renderer::TextureError& e){
     logline(string("Texture input error: ")+e.what());code=dropTexture;
    }catch(const Renderer::FeatureError& e){
     logline(string("NGX: ")+e.what());code=dropDLSS;
    }catch(const std::exception& e){
     logline(string(building?"Scene build: ":"GPU worker: ")+e.what());
     // Preserve the last committed scene. Retry a failed allocation once,
     // with the old slot freed to reduce peak VRAM. Never blame DLSS for it.
     if(building&&!retriedBuild&&gpu.recoverBuild(Renderer::sceneIndex((UINT*)src))){
      retriedBuild=true;code=retry;
     }else code=disableDXR;
    }
    gpu.cacheReport(reinterpret_cast<UINT*>(src));
    PostMessage(window,WM_APP+2,code,0);
   }
   if(gpu.fence&&gpu.eventHandle){
    try{gpu.retire();}catch(const std::exception& e){logline(e.what());}
    gpu.sharedInput.Reset();gpu.mappedHeap.Reset();
   }
   if(SUCCEEDED(apartment))CoUninitialize();
  });
 }
 void post(BYTE* src,Pair input={}){
  if(occupied.exchange(true))return;
  {
   std::lock_guard<std::mutex> lk(mutex);
   pair=std::move(input);job=src;serial=graphics->epoch.load();jobDocument=document;
  }
  event.notify_one();
 }
 void complete(WPARAM state){
  occupied=false;
  if(!web||!controller)return;
  const wchar_t* msg=L"done";
  switch(state){
   case native:msg=L"presented";break;
   case stale:msg=L"dropped";break;
   case dropTexture:textures.disable("validation");msg=L"textureOff";break;
   case retry:msg=L"retry";break;
   case dropDLSS:graphics->capable=false;msg=L"native";break;
   case disableDXR:graphics->ready=false;msg=L"off";break;
  }
  if(pendingReady)resume();
  else if(activePage)web->PostWebMessageAsString(msg);
 }
 void resume(){
  if(!pendingReady||!web)return;
  try{readyForScript();}
  catch(const std::exception& e){logline(e.what());web->PostWebMessageAsString(L"off");}
 }
 void close(){
  if(!thread.joinable())return;
  {
   std::lock_guard<std::mutex> lk(mutex);
   closing=true;
  }
  event.notify_one();
  thread.join();textures.close();
 }
 ~FrameWorker(){close();}
};
FrameWorker* worker=nullptr;
void receive(const wstring& s){
 auto& gpu=*graphics;
 if(s==L"ready"){
  if(!worker->activePage)worker->readyForScript();
 }else if(s==L"frame"&&worker->activePage&&memory&&gpu.ready){
  worker->request();
 }else if(s==L"invalidate"){
  ++gpu.epoch;worker->cancelInput(true);
 }else if(s.find(L"log:")==0)logline(utf8(s.substr(4,1500)));
 else if(s.find(L"mode:")==0){
  ++gpu.epoch;
  wstring title=L"HasuCampus   |   ";
  title+=s==L"mode:3"?L"DXR  +  DLAA 原生":s==L"mode:2"?L"DXR  +  DLSS 质量":s==L"mode:1"?L"DXR 原生分辨率":L"原版";
  title+=L"    ·    F6 切换光影    F7 DLSS / DLAA    F11 全屏";
  SetWindowText(window,title.c_str());logline(utf8(title));
 }else if(s==L"fullscreen")PostMessage(window,WM_APP+1,0,0);
 else if(test&&s.find(L"snap:")==0)snapshot(utf8(s));
 else if(test&&s==L"preview"){
  ComPtr<IStream> png;
  check(SHCreateStreamOnFileEx((evidence/"window.png").c_str(),STGM_WRITE|STGM_CREATE|STGM_SHARE_EXCLUSIVE,FILE_ATTRIBUTE_NORMAL,TRUE,nullptr,&png));
  check(web->CapturePreview(COREWEBVIEW2_CAPTURE_PREVIEW_IMAGE_FORMAT_PNG,png.Get(),Callback<ICoreWebView2CapturePreviewCompletedHandler>(
   [png](HRESULT hr){
    png->Commit(STGC_DEFAULT);logline("Composited WebView capture "+hexcode(hr));
    web->PostWebMessageAsString(L"captured");return S_OK;
   }
  ).Get()));
 }
 else if(test&&s==L"exit"){logline("Test finished");PostMessage(window,WM_CLOSE,0,0);}
}
void bounds(){
 if(!controller)return;
 RECT r;GetClientRect(window,&r);controller->put_Bounds(r);
}
void attach(ICoreWebView2Controller *c){
 controller=c;check(controller->get_CoreWebView2(&web));
 if(NativeSurface::preferNative()){
  try{
   ComPtr<ICoreWebView2Controller2> glass;check(controller.As(&glass));
   check(glass->put_DefaultBackgroundColor({0,0,0,0}));
   graphics->surface.attach(window);
  }catch(const std::exception& e){
   graphics->surface.disable();logline(string("Using WebGL presenter: ")+e.what());
  }
 }
 ComPtr<ICoreWebView2Settings> settings;web->get_Settings(&settings);
 settings->put_AreDevToolsEnabled(FALSE);settings->put_AreDefaultContextMenusEnabled(FALSE);
 ComPtr<ICoreWebView2Settings3> extra;if(SUCCEEDED(settings.As(&extra)))extra->put_AreBrowserAcceleratorKeysEnabled(FALSE);
 if(test){ComPtr<ICoreWebView2_8> mute;if(SUCCEEDED(web.As(&mute)))mute->put_IsMuted(TRUE);}
 EventRegistrationToken token={};
 check(web->add_NavigationStarting(Callback<ICoreWebView2NavigationStartingEventHandler>([](ICoreWebView2*,ICoreWebView2NavigationStartingEventArgs* args){
  LPWSTR uri=nullptr;args->get_Uri(&uri);if(!uri||wstring(uri).find(address)!=0)args->put_Cancel(TRUE);
  else worker->navigating();
  CoTaskMemFree(uri);return S_OK;
 }).Get(),&token));
 check(web->add_NewWindowRequested(Callback<ICoreWebView2NewWindowRequestedEventHandler>([](ICoreWebView2*,ICoreWebView2NewWindowRequestedEventArgs* a){
  a->put_Handled(TRUE);return S_OK;
 }).Get(),&token));
 check(web->AddWebResourceRequestedFilter(L"*",COREWEBVIEW2_WEB_RESOURCE_CONTEXT_ALL));
 check(web->add_WebResourceRequested(Callback<ICoreWebView2WebResourceRequestedEventHandler>([](ICoreWebView2*,ICoreWebView2WebResourceRequestedEventArgs *args){
  try{resource(args);}catch(std::exception& e){logline(e.what());return E_FAIL;}return S_OK;
 }).Get(),&token));
 check(web->add_WebMessageReceived(Callback<ICoreWebView2WebMessageReceivedEventHandler>([](ICoreWebView2*,ICoreWebView2WebMessageReceivedEventArgs *args){
  LPWSTR uri=nullptr;args->get_Source(&uri);bool allow=uri&&wstring(uri).find(address)==0;CoTaskMemFree(uri);
  LPWSTR txt=nullptr;
  if(allow&&SUCCEEDED(args->TryGetWebMessageAsString(&txt))){
   try{receive(txt);}catch(std::exception& e){
    logline(string("Renderer error: ")+e.what());
    graphics->ready=false;web->PostWebMessageAsString(L"off");
   }
   CoTaskMemFree(txt);
  }
  return S_OK;
 }).Get(),&token));
 bounds();controller->put_IsVisible(TRUE);
 check(web->Navigate(L"https://hasu.local/index.html?lang=zh&music=2&maika=1&dorm=1&pov=1&people=1&play=1&wear=1"));
 if(!test)controller->MoveFocus(COREWEBVIEW2_MOVE_FOCUS_REASON_PROGRAMMATIC);
}
LRESULT CALLBACK proc(HWND hwnd,UINT m,WPARAM wp,LPARAM lp){
 static bool full=false;static WINDOWPLACEMENT place={sizeof(place)};
 if(m==WM_TIMER&&wp==1){
  worker->timeout();
  return 0;
 }
 if(m==WM_SIZE){bounds();if(controller)controller->put_IsVisible(wp!=SIZE_MINIMIZED);}
 if(m==WM_SETFOCUS&&controller&&!test)controller->MoveFocus(COREWEBVIEW2_MOVE_FOCUS_REASON_PROGRAMMATIC);
 if(m==WM_APP+2){worker->complete(wp);return 0;}
 if(m==WM_APP+3){worker->resume();return 0;}
 if(m==WM_APP+1){
  if(!full){
   GetWindowPlacement(hwnd,&place);
   MONITORINFO mon={sizeof(mon)};GetMonitorInfo(MonitorFromWindow(hwnd,MONITOR_DEFAULTTONEAREST),&mon);
   RECT r=mon.rcMonitor;SetWindowLong(hwnd,GWL_STYLE,WS_POPUP|WS_VISIBLE);
   SetWindowPos(hwnd,HWND_TOP,r.left,r.top,r.right-r.left,r.bottom-r.top,SWP_FRAMECHANGED);
  }else{
   SetWindowLong(hwnd,GWL_STYLE,WS_OVERLAPPEDWINDOW|WS_VISIBLE);SetWindowPlacement(hwnd,&place);
   SetWindowPos(hwnd,nullptr,0,0,0,0,SWP_NOMOVE|SWP_NOSIZE|SWP_FRAMECHANGED|SWP_NOZORDER);
  }
  full=!full;return 0;
 }
 if(m==WM_DESTROY){++graphics->epoch;worker->close();if(controller)controller->Close();PostQuitMessage(0);return 0;}
 return DefWindowProc(hwnd,m,wp,lp);
}
int WINAPI wWinMain(HINSTANCE app,HINSTANCE,LPWSTR arg,int){
 test=wstring(arg)==L"--test";
 SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2);
 CoInitializeEx(nullptr,COINIT_APARTMENTTHREADED);
 try{
  wchar_t path[MAX_PATH];GetModuleFileName(nullptr,path,MAX_PATH);
  fs::current_path(fs::path(path).parent_path());
  evidence=fs::current_path().parent_path()/"evidence";
  GetEnvironmentVariable(L"LOCALAPPDATA",path,MAX_PATH);
  profile=test?fs::current_path().parent_path()/"test"/"profile":fs::path(path)/"HasuCampusRTX";
  fs::create_directories(profile);if(test)fs::create_directories(evidence);
  logfile.open(test?evidence/"run.log":profile/"run.log");logline("HasuCampus RTX");
  root=fs::current_path().parent_path().parent_path()/"HasuCampus"/"data";
  if(!fs::exists(root/"resources.json"))root=L"F:\\Download\\HasuCampus\\data";
  if(GetEnvironmentVariable(L"HASU_CAMPUS_ROOT",path,MAX_PATH))root=fs::path(path)/"data";
  string json=readfile(root/"resources.json");size_t pos=0;
  while((pos=json.find('"',pos))!=string::npos){
   size_t end=json.find('"',++pos);if(end==string::npos)break;files.insert(json.substr(pos,end-pos));pos=end+1;
  }
  logline("Local resource manifest "+std::to_string(files.size()));
  Renderer gpu;graphics=&gpu;
  FrameWorker renderer;worker=&renderer;
  WNDCLASS wc={};wc.hInstance=app;wc.lpfnWndProc=proc;wc.lpszClassName=L"CampusDXR";wc.hCursor=LoadCursor(nullptr,IDC_ARROW);
  wc.hbrBackground=(HBRUSH)GetStockObject(BLACK_BRUSH);RegisterClass(&wc);
  int w=test?1600:std::min(1600,GetSystemMetrics(SM_CXSCREEN)*8/9);
  RECT r={0,0,w,w*9/16};AdjustWindowRect(&r,WS_OVERLAPPEDWINDOW,FALSE);
  window=CreateWindowEx(test?WS_EX_TOOLWINDOW|WS_EX_NOACTIVATE:0,wc.lpszClassName,L"HasuCampus RTX",WS_OVERLAPPEDWINDOW,
    test?-8000:CW_USEDEFAULT,test?0:CW_USEDEFAULT,r.right-r.left,r.bottom-r.top,nullptr,nullptr,app,nullptr);
  if(!window)throw std::runtime_error("Cannot open window");
  renderer.start();
  ShowWindow(window,test?SW_SHOWNOACTIVATE:SW_SHOW);
  wstring options=L"--force-high-performance-gpu --use-angle=d3d11 --disable-background-timer-throttling --disable-renderer-backgrounding --disable-backgrounding-occluded-windows --disable-features=CalculateNativeWinOcclusion";
  if((NativeSurface::preferNative()&&FrameWorker::preferTexture())||FrameWorker::inspectTexture())
   options+=L" --enable-features=msWebView2TextureStream";
  SetEnvironmentVariable(L"WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS",options.c_str());
  check(CreateCoreWebView2EnvironmentWithOptions(nullptr,(profile/"WebView").c_str(),nullptr,Callback<ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler>(
   [](HRESULT hr,ICoreWebView2Environment *e){
    if(FAILED(hr)){fail("WebView2 "+hexcode(hr));return hr;}env=e;
    return env->CreateCoreWebView2Controller(window,Callback<ICoreWebView2CreateCoreWebView2ControllerCompletedHandler>(
     [](HRESULT hr,ICoreWebView2Controller* c){
      try{check(hr);attach(c);}catch(std::exception& err){fail(err.what());}return S_OK;
     }).Get());
   }).Get()));
  MSG msg;while(GetMessage(&msg,nullptr,0,0)>0){TranslateMessage(&msg);DispatchMessage(&msg);}
  renderer.close();gpu.stats();web.Reset();shared.Reset();controller.Reset();env.Reset();logline("WebView closed");
 }catch(std::exception& err){fail(err.what());return 1;}
 logline("Graphics released");CoUninitialize();logline("Clean exit");return 0;
}
