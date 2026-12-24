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
 logfile<<(GetTickCount64()-start)<<" ms  "<<s<<std::endl;
}
void check(HRESULT hr){if(FAILED(hr))throw std::runtime_error("HRESULT "+hexcode(hr));}
string readfile(const fs::path& f){
 std::ifstream in(f,std::ios::binary);if(!in)throw std::runtime_error("Missing "+f.u8string());
 return {std::istreambuf_iterator<char>(in),std::istreambuf_iterator<char>()};
}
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
 // The original cache refresh picks up multi-material actors. The old pass
 // leaves red depth materials installed if a mesh has no userData.depth.
 patch(src,R"JS(let F=[];for(let J of d){let O=J.material.userData.depth;F.push(J.material,J.visible,J.layers.mask),J.layers.mask=1,!O||J.userData.noShadow||nt&&J.userData.far?J.visible=!1:(O.colorWrite=nt&&e.high,J.material=O)}let D=t.background;t.background=null,Wt.uLod.value=nt?0:1,s.setRenderTarget(P),s.clear(),s.render(t,Y),s.setRenderTarget(null),Wt.uLod.value=0,t.background=D,d.forEach((J,O)=>{J.material=F[O*3],J.visible=F[O*3+1],J.layers.mask=F[O*3+2]}),at.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse))JS",
       "campusRTX.shadowPass(d,t,s,P,Y,nt,e.high);at.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse)");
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
void receive(const wstring& s){
 auto& gpu=*graphics;
 if(s==L"ready"){
  if(!gpu.ready){web->PostWebMessageAsString(L"off");return;}
  ComPtr<ICoreWebView2Environment12> e;check(env.As(&e));
  check(e->CreateSharedBuffer(SHARED,&shared));check(shared->get_Buffer(&memory));
  ComPtr<ICoreWebView2_17> out;check(web.As(&out));
  check(out->PostSharedBufferToScript(shared.Get(),COREWEBVIEW2_SHARED_BUFFER_ACCESS_READ_WRITE,gpu.capable?L"3":L"1"));
 }else if(s==L"frame"&&memory&&gpu.ready){
  if(((UINT*)memory)[226])gpu.build(memory,((UINT*)memory)[225]?1:0);
  gpu.draw(memory);
  web->PostWebMessageAsString(L"done");
 }else if(s.find(L"log:")==0)logline(utf8(s.substr(4,1500)));
 else if(s.find(L"mode:")==0){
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
 ComPtr<ICoreWebView2Settings> settings;web->get_Settings(&settings);
 settings->put_AreDevToolsEnabled(FALSE);settings->put_AreDefaultContextMenusEnabled(FALSE);
 ComPtr<ICoreWebView2Settings3> extra;if(SUCCEEDED(settings.As(&extra)))extra->put_AreBrowserAcceleratorKeysEnabled(FALSE);
 if(test){ComPtr<ICoreWebView2_8> mute;if(SUCCEEDED(web.As(&mute)))mute->put_IsMuted(TRUE);}
 EventRegistrationToken token={};
 check(web->add_NavigationStarting(Callback<ICoreWebView2NavigationStartingEventHandler>([](ICoreWebView2*,ICoreWebView2NavigationStartingEventArgs* args){
  LPWSTR uri=nullptr;args->get_Uri(&uri);if(!uri||wstring(uri).find(address)!=0)args->put_Cancel(TRUE);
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
    if(graphics->capable&&memory&&((UINT*)memory)[7]){graphics->capable=false;web->PostWebMessageAsString(L"native");}
    else {graphics->ready=false;web->PostWebMessageAsString(L"off");}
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
 if(m==WM_SIZE){bounds();if(controller)controller->put_IsVisible(wp!=SIZE_MINIMIZED);}
 if(m==WM_SETFOCUS&&controller&&!test)controller->MoveFocus(COREWEBVIEW2_MOVE_FOCUS_REASON_PROGRAMMATIC);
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
 if(m==WM_DESTROY){if(controller)controller->Close();PostQuitMessage(0);return 0;}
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
  root=L"F:\\Download\\HasuCampus\\data";
  if(GetEnvironmentVariable(L"HASU_CAMPUS_ROOT",path,MAX_PATH))root=fs::path(path)/"data";
  string json=readfile(root/"resources.json");size_t pos=0;
  while((pos=json.find('"',pos))!=string::npos){
   size_t end=json.find('"',++pos);if(end==string::npos)break;files.insert(json.substr(pos,end-pos));pos=end+1;
  }
  logline("Local resource manifest "+std::to_string(files.size()));
  Renderer gpu;graphics=&gpu;
  try{gpu.init(profile);}catch(std::exception& e){logline(e.what());}
  WNDCLASS wc={};wc.hInstance=app;wc.lpfnWndProc=proc;wc.lpszClassName=L"CampusDXR";wc.hCursor=LoadCursor(nullptr,IDC_ARROW);
  wc.hbrBackground=(HBRUSH)GetStockObject(BLACK_BRUSH);RegisterClass(&wc);
  int w=test?1600:std::min(1600,GetSystemMetrics(SM_CXSCREEN)*8/9);
  RECT r={0,0,w,w*9/16};AdjustWindowRect(&r,WS_OVERLAPPEDWINDOW,FALSE);
  window=CreateWindowEx(test?WS_EX_TOOLWINDOW|WS_EX_NOACTIVATE:0,wc.lpszClassName,L"HasuCampus RTX",WS_OVERLAPPEDWINDOW,
    test?-8000:CW_USEDEFAULT,test?0:CW_USEDEFAULT,r.right-r.left,r.bottom-r.top,nullptr,nullptr,app,nullptr);
  ShowWindow(window,test?SW_SHOWNOACTIVATE:SW_SHOW);
  SetEnvironmentVariable(L"WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS",L"--force-high-performance-gpu --use-angle=d3d11 --disable-background-timer-throttling --disable-renderer-backgrounding --disable-backgrounding-occluded-windows --disable-features=CalculateNativeWinOcclusion");
  check(CreateCoreWebView2EnvironmentWithOptions(nullptr,(profile/"WebView").c_str(),nullptr,Callback<ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler>(
   [](HRESULT hr,ICoreWebView2Environment *e){
    if(FAILED(hr)){fail("WebView2 "+hexcode(hr));return hr;}env=e;
    return env->CreateCoreWebView2Controller(window,Callback<ICoreWebView2CreateCoreWebView2ControllerCompletedHandler>(
     [](HRESULT hr,ICoreWebView2Controller* c){
      try{check(hr);attach(c);}catch(std::exception& err){fail(err.what());}return S_OK;
     }).Get());
   }).Get()));
  MSG msg;while(GetMessage(&msg,nullptr,0,0)>0){TranslateMessage(&msg);DispatchMessage(&msg);}
  gpu.stats();web.Reset();shared.Reset();controller.Reset();env.Reset();logline("WebView closed");
 }catch(std::exception& err){fail(err.what());return 1;}
 logline("Graphics released");CoUninitialize();logline("Clean exit");return 0;
}
