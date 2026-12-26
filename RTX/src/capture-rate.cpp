// Observe distinct images reaching Windows Graphics Capture, independent of
// the render worker's submission rate. Only samples the test CampusDXR HWND.
#include <windows.h>
#include <winrt/base.h>
#include <winrt/Windows.Foundation.h>
#include <winrt/Windows.Graphics.Capture.h>
#include <winrt/Windows.Graphics.DirectX.Direct3D11.h>
#include <d3d11.h>
#include <windows.graphics.capture.interop.h>
#include <windows.graphics.directx.direct3d11.interop.h>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <iomanip>
#include <iostream>
using namespace winrt;
using namespace winrt::Windows::Graphics;
using namespace winrt::Windows::Graphics::Capture;
using namespace winrt::Windows::Graphics::DirectX;
using namespace winrt::Windows::Graphics::DirectX::Direct3D11;
DWORD wanted;
HWND hwnd;
int wmain(int argc,wchar_t** argv){
 if(argc!=3)return 1;
 wanted=wcstoul(argv[1],nullptr,10);
 EnumWindows([](HWND w,LPARAM)->BOOL{
  DWORD pid=0;GetWindowThreadProcessId(w,&pid);
  wchar_t cls[128];GetClassNameW(w,cls,128);
  if(pid==wanted&&wcscmp(cls,L"CampusDXR")==0){hwnd=w;return FALSE;}return TRUE;
 },0);
 if(!hwnd)return 2;
 try{
  winrt::init_apartment(apartment_type::multi_threaded);
  com_ptr<ID3D11Device> dev;
  com_ptr<ID3D11DeviceContext> ctx;
  check_hresult(D3D11CreateDevice(nullptr,D3D_DRIVER_TYPE_HARDWARE,nullptr,D3D11_CREATE_DEVICE_BGRA_SUPPORT,nullptr,0,D3D11_SDK_VERSION,dev.put(),nullptr,ctx.put()));
  auto dxgi=dev.as<IDXGIDevice>();
  com_ptr<::IInspectable> wrapped;
  check_hresult(CreateDirect3D11DeviceFromDXGIDevice(dxgi.get(),wrapped.put()));
  auto cap=get_activation_factory<GraphicsCaptureItem,IGraphicsCaptureItemInterop>();
  GraphicsCaptureItem item{nullptr};
  check_hresult(cap->CreateForWindow(hwnd,guid_of<GraphicsCaptureItem>(),put_abi(item)));
  auto pool=Direct3D11CaptureFramePool::CreateFreeThreaded(wrapped.as<IDirect3DDevice>(),DirectXPixelFormat::B8G8R8A8UIntNormalized,4,item.Size());
  auto session=pool.CreateCaptureSession(item);
  session.IsCursorCaptureEnabled(false);
  auto signal=winrt::handle{CreateEventW(nullptr,FALSE,FALSE,nullptr)};
  auto subscription=pool.FrameArrived(auto_revoke,[&](auto&&,auto&&){SetEvent(signal.get());});
  session.StartCapture();
  D3D11_TEXTURE2D_DESC desc={};
  desc.Width=256;desc.Height=128;desc.Format=DXGI_FORMAT_B8G8R8A8_UNORM;
  desc.ArraySize=desc.MipLevels=desc.SampleDesc.Count=1;
  desc.Usage=D3D11_USAGE_STAGING;desc.CPUAccessFlags=D3D11_CPU_ACCESS_READ;
  com_ptr<ID3D11Texture2D> staging;check_hresult(dev->CreateTexture2D(&desc,nullptr,staging.put()));
  const auto end=GetTickCount64()+wcstoul(argv[2],nullptr,10);
  uint64_t prev=0;
  unsigned total=0;
  std::vector<double> timestamps;
  while(GetTickCount64()<end){
   if(WaitForSingleObject(signal.get(),70)!=WAIT_OBJECT_0)continue;
   for(auto frame=pool.TryGetNextFrame();frame;frame=pool.TryGetNextFrame()){
    const auto access=frame.Surface().as<::Windows::Graphics::DirectX::Direct3D11::IDirect3DDxgiInterfaceAccess>();
    com_ptr<ID3D11Texture2D> texture;check_hresult(access->GetInterface(__uuidof(ID3D11Texture2D),texture.put_void()));
    D3D11_TEXTURE2D_DESC d;texture->GetDesc(&d);if(d.Width<desc.Width||d.Height<desc.Height)return 6;
    UINT x=(d.Width-desc.Width)/2,y=(d.Height-desc.Height)/2;
    D3D11_BOX box={x,y,0,x+desc.Width,y+desc.Height,1};
    ctx->CopySubresourceRegion(staging.get(),0,0,0,0,texture.get(),0,&box);
    D3D11_MAPPED_SUBRESOURCE map={};check_hresult(ctx->Map(staging.get(),0,D3D11_MAP_READ,0,&map));
    uint64_t h=0;
    for(UINT r=0;r<desc.Height;r+=3){
     auto p=(const uint32_t*)((const BYTE*)map.pData+map.RowPitch*r);
     for(UINT k=0;k<desc.Width;k+=3)h=h*16777619u+(p[k]&0xffffff);
    }
    ctx->Unmap(staging.get(),0);
    const double now=frame.SystemRelativeTime().count()*.0001;
    if(!total||h!=prev)timestamps.push_back(now);
    prev=h;++total;frame.Close();
   }
  }
  subscription.revoke();session.Close();pool.Close();
  if(timestamps.size()<8){std::cout<<"Only "<<timestamps.size()<<" distinct images of "<<total<<" captures\n";return 5;}
  const double ms=timestamps.back()-timestamps.front();
  std::vector<double> delays;
  for(size_t j=1;j<timestamps.size();j++)delays.push_back(timestamps[j]-timestamps[j-1]);
  std::sort(delays.begin(),delays.end());
  std::cout<<std::fixed<<std::setprecision(2)<<"WGC captures="<<total<<" changed="<<timestamps.size()
           <<" duration="<<ms<<"ms rate="<<(delays.size()*1000./ms)
           <<"/s mean="<<(ms/delays.size())<<"ms p95="<<delays[size_t(delays.size()*.95)]<<"ms\n";
  return 0;
 }catch(hresult_error& ex){std::wcerr<<std::hex<<ex.code()<<ex.message().c_str();return 4;}
}
