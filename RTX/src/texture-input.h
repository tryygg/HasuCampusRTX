#pragma once
#include "texture-api.h"
#include <d3d11_4.h>
#include <memory>
#include <type_traits>
#include <array>
#pragma comment(lib,"d3d11.lib")

// Only the STA touches WebView or its keyed textures. Copy into app-owned
// storage during the callback, then signal the D3D12 queue without a CPU wait.
struct TexturePair {
 ComPtr<ID3D12Resource> image;
 ComPtr<ID3D11Texture2D> dest;
 ComPtr<ID3D12Fence> ready;
 UINT64 value=0;
 UINT w=0,h=0,page=0,stamp=0,mask=0;
};
using Pair=std::shared_ptr<TexturePair>;
struct TextureInput {
 ComPtr<ICoreWebView2ExperimentalTextureStream> stream[2];
 ComPtr<ID3D11Device5> device;
 ComPtr<ID3D11DeviceContext4> context;
 ComPtr<ID3D11Fence> signal;
 ComPtr<ID3D12Fence> fence;
 ID3D12Device* target=nullptr;
 // Two recording slots, up to two incoming frames, one spare for a cut.
 std::array<Pair,5> pool;
 UINT64 serial=0;
 UINT page=0,consumed=0;
 bool enabled=false;
 EventRegistrationToken callbacks[2]={};

 static void expect(bool v,const char* msg){if(!v)throw std::runtime_error(msg);}
 void close(){
  enabled=false;
  for(int i=0;i<2;i++)if(stream[i]){
   stream[i]->remove_WebTextureReceived(callbacks[i]);stream[i].Reset();
  }
  pool={};signal.Reset();fence.Reset();context.Reset();device.Reset();
 }
 void reset(){
  consumed=0;++page;
  for(auto& p:pool)if(p&&p.use_count()==1)p->stamp=0;
 }
 template<class T>void share(ID3D12DeviceChild* src,ComPtr<T>& out){
  HANDLE handle=nullptr;
  check(target->CreateSharedHandle(src,nullptr,GENERIC_ALL,nullptr,&handle));
  HRESULT hr;
  if constexpr(std::is_same_v<T,ID3D11Fence>)hr=device->OpenSharedFence(handle,IID_PPV_ARGS(&out));
  else hr=device->OpenSharedResource1(handle,IID_PPV_ARGS(&out));
  CloseHandle(handle);check(hr);
 }
 template<class Notify>
 void init(ICoreWebView2Environment* env,ID3D12Device* gpu,Notify notify){
  target=gpu;
  ComPtr<ICoreWebView2ExperimentalEnvironment12> api;check(env->QueryInterface(IID_PPV_ARGS(&api)));
  ComPtr<IDXGIFactory4> factory;check(CreateDXGIFactory2(0,IID_PPV_ARGS(&factory)));
  ComPtr<IDXGIAdapter> adapter;auto luid=gpu->GetAdapterLuid();
  check(factory->EnumAdapterByLuid(luid,IID_PPV_ARGS(&adapter)));
  UINT64 browser=0;
  if(SUCCEEDED(api->get_RenderAdapterLUID(&browser))&&browser)
    expect(!memcmp(&luid,&browser,sizeof(luid)),"WebView on another adapter");
  ComPtr<ID3D11Device> d;ComPtr<ID3D11DeviceContext> c;
  check(D3D11CreateDevice(adapter.Get(),D3D_DRIVER_TYPE_UNKNOWN,nullptr,D3D11_CREATE_DEVICE_BGRA_SUPPORT,
                         nullptr,0,D3D11_SDK_VERSION,&d,nullptr,&c));
  check(d.As(&device));check(c.As(&context));
  check(target->CreateFence(0,D3D12_FENCE_FLAG_SHARED,IID_PPV_ARGS(&fence)));
  share(fence.Get(),signal);
  using Handler=ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventHandler;
  using Args=ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventArgs;
  for(UINT plane=0;plane<2;plane++){
   auto& s=stream[plane];
   check(api->CreateTextureStream(plane?L"hasu-depth":L"hasu-color",device.Get(),&s));
   check(s->AddAllowedOrigin(L"https://hasu.local",TRUE));
   check(s->add_WebTextureReceived(Callback<Handler>(
    [this,notify,plane](ICoreWebView2ExperimentalTextureStream*,Args* args){
     if(!enabled)return S_OK;
     try{if(receive(args,plane))notify();}
     catch(const std::exception& e){disable(e.what());notify();}
     return S_OK;
    }).Get(),&callbacks[plane]));
  }
  enabled=true;
 }
 void disable(const string& why){
  if(enabled)logline("Texture input fallback: "+why);
  // The renderer retains submitted images up to their completion fences.
  enabled=false;pool={};
 }
 Pair create(UINT w,UINT h){
  auto p=std::make_shared<TexturePair>();
  D3D12_HEAP_PROPERTIES heap={};heap.Type=D3D12_HEAP_TYPE_DEFAULT;heap.CreationNodeMask=heap.VisibleNodeMask=1;
  D3D12_RESOURCE_DESC desc={};
  desc.Dimension=D3D12_RESOURCE_DIMENSION_TEXTURE2D;
  desc.Width=w;desc.Height=h*2;desc.DepthOrArraySize=desc.MipLevels=desc.SampleDesc.Count=1;
  desc.Format=DXGI_FORMAT_R8G8B8A8_TYPELESS;
  // Direct3D 11 requires the render-target bind flag for shared textures.
  desc.Flags=D3D12_RESOURCE_FLAG_ALLOW_SIMULTANEOUS_ACCESS|D3D12_RESOURCE_FLAG_ALLOW_RENDER_TARGET;
  check(target->CreateCommittedResource(&heap,D3D12_HEAP_FLAG_SHARED,&desc,D3D12_RESOURCE_STATE_COMMON,
                                       nullptr,IID_PPV_ARGS(&p->image)));
  share(p->image.Get(),p->dest);
  p->ready=fence;p->w=w;p->h=h;return p;
 }
 Pair reserve(UINT stamp,UINT w,UINT h){
  Pair* oldest=nullptr;
  for(auto& p:pool){
   if(p&&p.use_count()>1)continue;
   if(p&&p->page==page&&p->stamp==stamp)return p;
   if(!oldest||(*oldest&&(!p||p->stamp<(*oldest)->stamp)))oldest=&p;
  }
  for(auto& p:pool){
   if(p&&p.use_count()==1&&(p->page!=page||p->stamp<=consumed)&&p->w==w&&p->h==h){oldest=&p;break;}
  }
  expect(oldest,"No free texture pair");
  auto& p=*oldest;
  if(!p||p->w!=w||p->h!=h)p=create(w,h);
  p->page=page;p->stamp=stamp;p->mask=0;return p;
 }
 bool receive(ICoreWebView2ExperimentalTextureStreamWebTextureReceivedEventArgs* args,UINT plane){
  ComPtr<ICoreWebView2ExperimentalWebTexture> frame;check(args->get_WebTexture(&frame));
  UINT64 time=0;check(frame->get_Timestamp(&time));
  const UINT stamp=UINT(time);
  if((time>>32)!=page||stamp<=consumed)return false;
  ComPtr<IUnknown> src;check(frame->get_Resource(&src));
  ComPtr<ID3D11Texture2D> tex;check(src.As(&tex));
  D3D11_TEXTURE2D_DESC d;tex->GetDesc(&d);
  expect(d.Format==DXGI_FORMAT_R8G8B8A8_UNORM&&d.MipLevels==1&&d.ArraySize==1&&d.SampleDesc.Count==1&&
         UINT64(d.Width)*d.Height<=4194304&&d.Height<=4096,"Unexpected RGBA texture");
  auto p=reserve(stamp,d.Width,d.Height);
  expect(p->w==d.Width&&p->h==d.Height&&!(p->mask&(1u<<plane)),"Mismatched texture pair");
  ComPtr<IDXGIKeyedMutex> key;check(tex.As(&key));
  expect(key->AcquireSync(0,0)==S_OK,"Texture still busy");
  context->CopySubresourceRegion(p->dest.Get(),0,0,plane*d.Height,0,tex.Get(),0,nullptr);
  check(key->ReleaseSync(0));
  p->mask|=1u<<plane;
  if(p->mask!=3)return false;
  p->value=++serial;
  check(context->Signal(signal.Get(),serial));context->Flush();
  return true;
 }
 Pair take(UINT stamp){
  for(auto& p:pool)if(p&&p.use_count()==1&&p->page==page&&p->stamp==stamp&&p->mask==3){
   consumed=stamp;return p;
  }
  return {};
 }
};
