#pragma once
#include <dcomp.h>
#include <atomic>
#include <cstdlib>
#pragma comment(lib,"dcomp.lib")

// A bottom visual on the client HWND, below WebView2's transparent HTML.
// All swap-chain work, including Present and resizing, is done by the GPU thread.
struct NativeSurface {
 ComPtr<IDCompositionDevice> composition;
 ComPtr<IDCompositionTarget> target;
 ComPtr<IDCompositionVisual> layer;
 ComPtr<IDXGIFactory6> factory;
 ComPtr<IDXGISwapChain3> swap;
 ComPtr<ID3D12Resource> front[3];
 HWND hwnd=nullptr;
 UINT width=0,height=0;
 RECT bounds{};
 float region[4]={};
 DXGI_FORMAT format=DXGI_FORMAT_R8G8B8A8_UNORM;
 bool enabled=false,hdr=false;
 HMONITOR display=nullptr;
 bool panelHDR=false;

 static bool preferNative(){
  const auto flag=_wgetenv(L"HASU_PRESENT");
  if(flag)return _wcsicmp(flag,L"webgl")!=0;
  return !test; // Automated canvas snapshots require an app-readable target.
 }
 void attach(HWND parent){
  hwnd=parent;
  check(CreateDXGIFactory2(0,IID_PPV_ARGS(&factory)));
  check(DCompositionCreateDevice(nullptr,IID_PPV_ARGS(&composition)));
  check(composition->CreateTargetForHwnd(hwnd,FALSE,&target));
  check(composition->CreateVisual(&layer));
  check(target->SetRoot(layer.Get()));
  check(composition->Commit());
  enabled=true;
 }
 void disable(){
  enabled=false;
  if(layer){layer->SetContent(nullptr);composition->Commit();}
 }
 void monitor(){
  HMONITOR handle=MonitorFromWindow(hwnd,MONITOR_DEFAULTTONEAREST);
  if(handle==display&&factory->IsCurrent())return;
  if(!factory->IsCurrent())check(CreateDXGIFactory2(0,IID_PPV_ARGS(&factory)));
  display=handle;
  panelHDR=false;
  for(UINT a=0;;a++){
   ComPtr<IDXGIAdapter1> adapter;
   if(FAILED(factory->EnumAdapters1(a,&adapter)))break;
   for(UINT n=0;;n++){
    ComPtr<IDXGIOutput> output;
    if(FAILED(adapter->EnumOutputs(n,&output)))break;
    ComPtr<IDXGIOutput6> modern;DXGI_OUTPUT_DESC1 d{};
    if(FAILED(output.As(&modern))||FAILED(modern->GetDesc1(&d))||d.Monitor!=display)continue;
    logline("Display: "+std::to_string(d.BitsPerColor)+" bpc, color space "+std::to_string(d.ColorSpace));
    panelHDR=d.BitsPerColor>=10&&d.ColorSpace==DXGI_COLOR_SPACE_RGB_FULL_G2084_NONE_P2020;
    return;
   }
  }
 }
 void open(ID3D12CommandQueue* queue,UINT x,UINT y,bool wide){
  DXGI_SWAP_CHAIN_DESC1 d={};
  d.Width=x;d.Height=y;d.SampleDesc.Count=1;d.BufferCount=3;
  d.Format=wide?DXGI_FORMAT_R10G10B10A2_UNORM:DXGI_FORMAT_R8G8B8A8_UNORM;
  d.BufferUsage=DXGI_USAGE_RENDER_TARGET_OUTPUT;
  d.SwapEffect=DXGI_SWAP_EFFECT_FLIP_SEQUENTIAL;
  d.Scaling=DXGI_SCALING_STRETCH;
  d.AlphaMode=DXGI_ALPHA_MODE_PREMULTIPLIED;
  ComPtr<IDXGISwapChain1> chain;
  check(factory->CreateSwapChainForComposition(queue,&d,nullptr,&chain));
  ComPtr<IDXGISwapChain3> next;check(chain.As(&next));
  if(wide){
   constexpr auto space=DXGI_COLOR_SPACE_RGB_FULL_G2084_NONE_P2020;
   UINT supported=0;check(next->CheckColorSpaceSupport(space,&supported));
   if(!(supported&DXGI_SWAP_CHAIN_COLOR_SPACE_SUPPORT_FLAG_PRESENT))throw std::runtime_error("Unsupported HDR10 presentation");
   check(next->SetColorSpace1(space));
  }
  for(UINT j=0;j<3;j++)check(next->GetBuffer(j,IID_PPV_ARGS(front[j].ReleaseAndGetAddressOf())));
  check(layer->SetContent(next.Get()));
  format=d.Format;hdr=wide;swap=next;width=x;height=y;
  bounds={};
  logline("DXGI composition "+std::to_string(x)+"x"+std::to_string(y)+(wide?" HDR10":" SDR"));
 }
 template<class Retire>
 void prepare(ID3D12CommandQueue* queue,UINT x,UINT y,const float* viewport,Retire retire){
  monitor();
  if(!swap||x!=width||y!=height||panelHDR!=hdr){
   // No front buffer can be replaced while an older list references it.
   if(swap)retire();
   if(panelHDR){
    try{open(queue,x,y,true);}
    catch(const std::exception& e){
     logline(string("HDR10 not available, using SDR: ")+e.what());
     panelHDR=false;open(queue,x,y,false);
    }
   }else open(queue,x,y,false);
  }
  RECT r={};GetClientRect(hwnd,&r);
  if(!EqualRect(&r,&bounds)||memcmp(region,viewport,sizeof(region))){
   bounds=r;memcpy(region,viewport,sizeof(region));
   const float sx=float(std::max(1L,r.right)),sy=float(std::max(1L,r.bottom));
   if(!(region[2]>0&&region[2]<=1.1f&&region[3]>0&&region[3]<=1.1f))throw std::runtime_error("Bad viewport");
   D2D_MATRIX_3X2_F m={sx*region[2]/x,0,0,sy*region[3]/y,sx*region[0],sy*region[1]};
   check(layer->SetTransform(m));check(composition->Commit());
  }
 }
 void copy(ID3D12GraphicsCommandList* list,ID3D12Resource* source,UINT stride){
  auto back=front[swap->GetCurrentBackBufferIndex()].Get();
  D3D12_RESOURCE_BARRIER b={};
  b.Type=D3D12_RESOURCE_BARRIER_TYPE_TRANSITION;
  b.Transition={back,0,D3D12_RESOURCE_STATE_PRESENT,D3D12_RESOURCE_STATE_COPY_DEST};
  D3D12_TEXTURE_COPY_LOCATION src={},dst={};
  src.pResource=source;src.Type=D3D12_TEXTURE_COPY_TYPE_PLACED_FOOTPRINT;
  src.PlacedFootprint.Footprint={format,width,height,1,stride*4};
  dst.pResource=back;dst.Type=D3D12_TEXTURE_COPY_TYPE_SUBRESOURCE_INDEX;
  list->ResourceBarrier(1,&b);
  list->CopyTextureRegion(&dst,0,0,0,&src,nullptr);
  std::swap(b.Transition.StateBefore,b.Transition.StateAfter);
  list->ResourceBarrier(1,&b);
 }
};
