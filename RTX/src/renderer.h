#pragma once
#include <d3d12.h>
#include <dxgi1_6.h>
#include <cmath>
#include "presenter.h"
#include "nvsdk_ngx.h"
#include "nvsdk_ngx_helpers.h"
#include "nvsdk_ngx_helpers_d3d.h"
using Buffer=ComPtr<ID3D12Resource>;
constexpr UINT MiB=1024*1024, SHARED=256*MiB, MESH=48*MiB, OUT_OFFSET=32*MiB, HEADER=4096;
constexpr auto UAV=D3D12_RESOURCE_STATE_UNORDERED_ACCESS, READ=D3D12_RESOURCE_STATE_NON_PIXEL_SHADER_RESOURCE;
constexpr auto AS=D3D12_RESOURCE_STATE_RAYTRACING_ACCELERATION_STRUCTURE;
struct Renderer {
 struct FeatureError:std::runtime_error {using std::runtime_error::runtime_error;};
 struct TextureError:std::runtime_error {using std::runtime_error::runtime_error;};
 bool recording=false;
 NativeSurface surface;
 std::atomic<unsigned> epoch{0};
 unsigned jobEpoch=0,document=0;
 void* mappedUpload=nullptr;
 void* mappedReadback=nullptr;
 UINT pitch=0;
 bool direct=false;
 bool stale()const{return epoch.load()!=jobEpoch;}
 ComPtr<ID3D12Device5> dev;
 ComPtr<ID3D12GraphicsCommandList4> cmd;
 ComPtr<ID3D12CommandQueue> queue;
 ComPtr<ID3D12CommandAllocator> alloc;
 ComPtr<ID3D12Fence> fence;
 ComPtr<ID3D12DescriptorHeap> heap;
 ComPtr<ID3D12RootSignature> sig;
 ComPtr<ID3D12PipelineState> light,resolve,present,lightGPU,resolveGPU;
 // Each command list owns its allocator, constants, SRV and a reference
 // to its input until the queue has passed that submission's fence.
 struct Flight {
  ComPtr<ID3D12CommandAllocator> alloc;
  ComPtr<ID3D12GraphicsCommandList4> cmd;
  Buffer constants;
  void* mapped=nullptr;
  Pair texture;
  UINT64 at=0;
 } flights[2];
 // Optional --test counters, read only when the allocator's fence already
 // completed. No timing resources or extra waits in normal play.
 struct GpuTiming {
  static constexpr UINT marks=5;
  ComPtr<ID3D12QueryHeap> heap;
  Buffer stamps;
  UINT64 frequency=0;
  bool pending[2]={};
  void init(Renderer& r){
   D3D12_QUERY_HEAP_DESC d={D3D12_QUERY_HEAP_TYPE_TIMESTAMP,2*marks,0};
   check(r.queue->GetTimestampFrequency(&frequency));
   check(r.dev->CreateQueryHeap(&d,IID_PPV_ARGS(&heap)));
   stamps=r.resource(2*marks*sizeof(UINT64),D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
  }
  void collect(UINT slot,float* out){
   if(!pending[slot])return;
   pending[slot]=false;
   const SIZE_T begin=slot*marks*sizeof(UINT64);
   D3D12_RANGE range={begin,begin+marks*sizeof(UINT64)},none={};
   void* ptr=nullptr;
   check(stamps->Map(0,&range,&ptr));
   const auto values=static_cast<const UINT64*>(ptr)+slot*marks;
   for(UINT i=0;i<marks-1;++i)out[i]=float(1000.*(values[i+1]-values[i])/frequency);
   stamps->Unmap(0,&none);
  }
  void mark(Renderer& r,UINT index){
   const UINT first=r.active*marks;
   r.cmd->EndQuery(heap.Get(),D3D12_QUERY_TYPE_TIMESTAMP,first+index);
   if(index+1==marks){
    r.cmd->ResolveQueryData(heap.Get(),D3D12_QUERY_TYPE_TIMESTAMP,first,marks,stamps.Get(),first*sizeof(UINT64));
    pending[r.active]=true;
   }
  }
 } timing;
 UINT active=0;
 UINT step=0,w=0,h=0,ow=0,oh=0;
 UINT64 tick=0,frames=0,evals=0;
 HANDLE eventHandle=nullptr;
 Buffer tex[6],staging,input,output,readback;
 Buffer movingRange,currentBias;
 // Conservative projection of tagged *triangles*, independent of camera,
 // jitter, weather and live-stage mask. Keep it with its own acceleration
 // structure. No per-frame traversal or full-screen classification pass.
 struct GlassGrid {
  float grid[4]{},height[4]{};
  UINT rows[128][4]{};
  void build(const BYTE* geometry,const UINT* paint,UINT count,UINT vertices,UINT panes){
   struct Bounds {float x,z,X,Z;};
   std::vector<Bounds> list;
   list.reserve(std::min(panes,count));
   auto* p=reinterpret_cast<const float*>(geometry);
   auto* ix=reinterpret_cast<const UINT*>(geometry+12*vertices);
   // The reflection shader accepts abs(t - receiver distance) < .20 m.
   // Pad every axis beyond that length, including the edge of the grid.
   constexpr float pad=.30f;
   float x0=1e9f,z0=x0,y0=x0,x1=-x0,z1=x1,y1=x1;
   for(UINT t=0;t<count;t++){
    if((paint[t]>>24)!=1)continue;
    Bounds b{1e9f,1e9f,-1e9f,-1e9f};
    for(UINT j=3*t;j<3*t+3;j++){
     const UINT k=vertices?ix[j]:j;
     if(vertices&&k>=vertices)return;
     auto* v=p+3*k;
     if(!(std::abs(v[0])<1e5f&&std::abs(v[1])<1e5f&&std::abs(v[2])<1e5f))return;
     b.x=std::min(b.x,v[0]-pad);b.X=std::max(b.X,v[0]+pad);
     b.z=std::min(b.z,v[2]-pad);b.Z=std::max(b.Z,v[2]+pad);
     y0=std::min(y0,v[1]-pad);y1=std::max(y1,v[1]+pad);
    }
    x0=std::min(x0,b.x);x1=std::max(x1,b.X);
    z0=std::min(z0,b.z);z1=std::max(z1,b.Z);
    list.push_back(b);
   }
   if(list.empty()||list.size()!=panes)return; // keep the exhaustive probe
   grid[0]=x0;grid[1]=z0;grid[2]=128/(x1-x0);grid[3]=128/(z1-z0);
   height[0]=y0;height[1]=y1;height[2]=1;
   auto cell=[](float v){return std::clamp(int(v),0,127);};
   for(auto& b:list){
    const int left=cell((b.x-x0)*grid[2]),right=cell((b.X-x0)*grid[2]);
    const int top=cell((b.z-z0)*grid[3]),bottom=cell((b.Z-z0)*grid[3]);
    for(int z=top;z<=bottom;z++)for(int x=left;x<=right;x++)
     rows[z][x>>5]|=1u<<(x&31);
   }
   if(test){
    int occupied=0;
    for(auto& row:rows)for(UINT word:row)for(;word;word&=word-1)occupied++;
    logline("Glass grid cells="+std::to_string(occupied)+" of 16384");
   }
  }
 };
 static_assert(480*sizeof(UINT)+sizeof(GlassGrid)<=HEADER-sizeof(UINT));
 struct Scene {
  Buffer materials,blas[3],tlas;
  GlassGrid glassGrid;
  UINT count=0,key=0,page=0,glass=0;
  UINT64 lastFence=0,lastSeen=0;
 } scene[2],recent;
 ComPtr<IDXGIAdapter3> memoryAdapter;
 UINT64 checkedAt=0;
 // The page owns its own cache keys. Neither reloading WebView nor
 // revisiting a scene with edited buffers may hit an earlier acceleration
 // structure. Rooms have no keys and the campus has its own persistent slot.
 bool conserve=true;
 UINT64 spare=0;
 void inspectBudget(bool force){
  const auto now=GetTickCount64();
  if(!force&&now-checkedAt<1250)return;
  checkedAt=now;
  DXGI_QUERY_VIDEO_MEMORY_INFO info{};
  const bool ok=memoryAdapter&&SUCCEEDED(memoryAdapter->QueryVideoMemoryInfo(0,DXGI_MEMORY_SEGMENT_GROUP_LOCAL,&info));
  spare=ok&&info.Budget>info.CurrentUsage?info.Budget-info.CurrentUsage:0;
  // Hysteresis avoids reloading and discarding when a compositor or another
  // application draws near the limit. No change to resolution or ray count.
  MEMORYSTATUSEX mem{};mem.dwLength=sizeof(mem);
  const bool measured=GlobalMemoryStatusEx(&mem)!=FALSE;
  const UINT64 freeRam=measured?std::min(mem.ullAvailPhys,mem.ullAvailPageFile):0;
  const bool low=spare<UINT64(conserve?1536:960)*MiB||
                 (measured&&freeRam<UINT64(conserve?2560:1536)*MiB);
  if(low!=conserve||force&&test)
   logline("Walk cache "+string(low?"trim":"ready")+", DXGI spare MiB="+std::to_string(spare/MiB)+
           ", available memory MiB="+std::to_string(freeRam/MiB));
  conserve=low;
 }
 void cacheReport(UINT* h){
  // Called on the GPU thread before the completion message. Check the
  // budget at most once per interval on an uninterrupted walk.
  inspectBudget(false);
  const auto now=GetTickCount64();
  auto discard=[&](Scene& sc){
   if(sc.key&&(conserve||sc.page!=document||now-sc.lastSeen>90000)&&sc.lastFence<=fence->GetCompletedValue())sc={};
  };
  // The campus has its own slot. Age the two walks independently during
  // a campus detour, honoring memory pressure and each last-use fence.
  if(!sceneIndex(h))discard(scene[1]);
  discard(recent);
  h[271]=scene[1].page==document?scene[1].key:0;
  h[272]=recent.page==document?recent.key:0;
  h[273]=conserve?1:0;
 }
 // Slot zero is the campus. A walk and a campus interior cannot be
 // active together. Slot selection is independent of the shading flags.
 static UINT sceneIndex(const UINT* header){return header[225]||header[230]?1u:0u;}
 NVSDK_NGX_Parameter *params=nullptr;
 NVSDK_NGX_Handle *dlss=nullptr;
 bool ngx=false,ready=false,capable=false;
 // A composited frame is complete from the producer's perspective after
 // Present is queued. Wait only at the next allocator/staging reuse point.
 void waitFor(UINT64 value){
  if(!value)return;
  if(fence->GetCompletedValue()<value){
   check(fence->SetEventOnCompletion(value,eventHandle));
   if(WaitForSingleObject(eventHandle,15000)!=WAIT_OBJECT_0)throw std::runtime_error("GPU timeout");
  }
  check(dev->GetDeviceRemovedReason());
 }
 void retire(){
  waitFor(tick);
  for(auto& f:flights)f.texture.reset();
 }
 void nextFlight(){
  active^=1;auto& f=flights[active];
  waitFor(f.at);f.texture.reset();
  alloc=f.alloc;cmd=f.cmd;
 }
 void begin(){
  check(alloc->Reset()); check(cmd->Reset(alloc.Get(),nullptr));recording=true;
 }
 void submit(bool flip=false,bool readsSharedHeader=false){
  check(cmd->Close());recording=false;
  ID3D12CommandList* arr[]={cmd.Get()};
  queue->ExecuteCommandLists(1,arr);
  HRESULT frameStatus=S_OK;
  if(flip&&!stale())frameStatus=surface.swap->Present(0,0);
  check(queue->Signal(fence.Get(),++tick));
  flights[active].at=tick;
  if(!flip||FAILED(frameStatus)||!frames||readsSharedHeader)retire();
  if(FAILED(frameStatus)){
   logline("DXGI fallback "+hexcode(frameStatus));surface.disable();
  }
 }
 void barrier(Buffer& a,D3D12_RESOURCE_STATES before,D3D12_RESOURCE_STATES after){
  D3D12_RESOURCE_BARRIER b={};
  b.Type=D3D12_RESOURCE_BARRIER_TYPE_TRANSITION;b.Transition={a.Get(),D3D12_RESOURCE_BARRIER_ALL_SUBRESOURCES,before,after};
  cmd->ResourceBarrier(1,&b);
 }
 void sync(){
  D3D12_RESOURCE_BARRIER b={}; b.Type=D3D12_RESOURCE_BARRIER_TYPE_UAV;cmd->ResourceBarrier(1,&b);
 }
 Buffer resource(UINT64 size,D3D12_RESOURCE_STATES state,D3D12_HEAP_TYPE type=D3D12_HEAP_TYPE_DEFAULT,UINT height=0,DXGI_FORMAT format=DXGI_FORMAT_UNKNOWN){
  if(!size)throw std::runtime_error("Empty GPU buffer");
  D3D12_HEAP_PROPERTIES p={};p.Type=type;p.CreationNodeMask=p.VisibleNodeMask=1;
  D3D12_RESOURCE_DESC d={};
  d.Dimension=height?D3D12_RESOURCE_DIMENSION_TEXTURE2D:D3D12_RESOURCE_DIMENSION_BUFFER;
  d.Width=size;d.Height=height?height:1;d.DepthOrArraySize=d.MipLevels=d.SampleDesc.Count=1;
  d.Format=format;d.Layout=height?D3D12_TEXTURE_LAYOUT_UNKNOWN:D3D12_TEXTURE_LAYOUT_ROW_MAJOR;
  if(state==UAV||state==AS)d.Flags=D3D12_RESOURCE_FLAG_ALLOW_UNORDERED_ACCESS;
  Buffer ret;check(dev->CreateCommittedResource(&p,D3D12_HEAP_FLAG_NONE,&d,state,nullptr,IID_PPV_ARGS(&ret)));return ret;
 }
 void upload(Buffer& a,const BYTE *data,size_t bytes){
  D3D12_RANGE noReads={0,0};void *p=nullptr;check(a->Map(0,&noReads,&p));memcpy(p,data,bytes);a->Unmap(0,nullptr);
 }
 // The host owns this view through renderer shutdown. Reuse its base
 // address instead of importing the same mapping a second time. On the
 // tested stack a file-handle import held commit even after process exit.
 bool mapOnFirstJob=false;
 ComPtr<ID3D12Heap> mappedHeap;
 Buffer sharedInput;
 UINT bank=0;
 void connectUpload(BYTE* address){
  mapOnFirstJob=false;
  // An imported heap covers both banks and the geometry tail, even when
  // frames arrive as shared textures. Under pressure only stage the bytes
  // of the active build. Preserve the same headroom as the cold cache.
  MEMORYSTATUSEX mem={sizeof(MEMORYSTATUSEX)};
  if(GlobalMemoryStatusEx(&mem)&&
     std::min(mem.ullAvailPhys,mem.ullAvailPageFile)<UINT64(2560)*MiB+SHARED+OUT_OFFSET){
   logline("Staging upload: low memory at first submission");
   return;
  }
  try{
   // D3D12 wraps the entire allocation, so never import a subview.
   MEMORY_BASIC_INFORMATION span{};
   if(!address||!VirtualQuery(address,&span,sizeof(span))||
      span.AllocationBase!=address||span.BaseAddress!=address||span.State!=MEM_COMMIT||
      span.RegionSize!=SHARED+OUT_OFFSET||span.Protect!=PAGE_READWRITE)
    throw std::runtime_error("Unexpected WebView2 mapping layout");
   ComPtr<ID3D12Heap> imported;
   check(dev->OpenExistingHeapFromAddress(address,IID_PPV_ARGS(&imported)));
   auto caps=imported->GetDesc();
   if(caps.SizeInBytes!=SHARED+OUT_OFFSET)throw std::runtime_error("Unexpected heap size");
   D3D12_RESOURCE_DESC d={};
   d.Dimension=D3D12_RESOURCE_DIMENSION_BUFFER;d.Layout=D3D12_TEXTURE_LAYOUT_ROW_MAJOR;
   d.Height=d.DepthOrArraySize=d.MipLevels=d.SampleDesc.Count=1;
   d.Width=SHARED+OUT_OFFSET;
   if(caps.Flags&D3D12_HEAP_FLAG_SHARED_CROSS_ADAPTER)d.Flags=D3D12_RESOURCE_FLAG_ALLOW_CROSS_ADAPTER;
   check(dev->CreatePlacedResource(imported.Get(),0,&d,D3D12_RESOURCE_STATE_GENERIC_READ,
                                  nullptr,IID_PPV_ARGS(&sharedInput)));
   mappedHeap=std::move(imported);
   logline("WebView2 mapped input, two D3D12 upload banks (host address)");
  }catch(const std::exception& e){logline(string("Staging upload: ")+e.what());}
 }
 void verifyCopy(BYTE *source,UINT bytes){
  retire();
  auto audit=resource(bytes,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
  begin();
  barrier(input,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_RESOURCE_STATE_COPY_SOURCE);
  cmd->CopyResource(audit.Get(),input.Get());
  barrier(input,D3D12_RESOURCE_STATE_COPY_SOURCE,D3D12_RESOURCE_STATE_COPY_DEST);
  submit();
  void* data=nullptr;check(audit->Map(0,nullptr,&data));
  bool exact=memcmp(data,source,bytes)==0;
  D3D12_RANGE none={};audit->Unmap(0,&none);
  if(!exact)throw std::runtime_error("D3D12 input mismatch");
  logline("Verified GPU upload "+std::to_string(bytes)+" bytes, bank "+std::to_string(bank));
 }
 void init(const fs::path& profile){
  ComPtr<IDXGIFactory6> fac;check(CreateDXGIFactory2(0,IID_PPV_ARGS(&fac)));
  ComPtr<IDXGIAdapter1> gpu;
  for(UINT i=0;SUCCEEDED(fac->EnumAdapterByGpuPreference(i,DXGI_GPU_PREFERENCE_HIGH_PERFORMANCE,IID_PPV_ARGS(&gpu)));i++){
   if(FAILED(D3D12CreateDevice(gpu.Get(),D3D_FEATURE_LEVEL_12_0,IID_PPV_ARGS(&dev))))continue;
   D3D12_FEATURE_DATA_D3D12_OPTIONS5 data={};
   dev->CheckFeatureSupport(D3D12_FEATURE_D3D12_OPTIONS5,&data,sizeof(data));
   DXGI_ADAPTER_DESC1 desc={};gpu->GetDesc1(&desc);
   logline("GPU "+utf8(desc.Description)+" DXR tier="+std::to_string(data.RaytracingTier));
   if(data.RaytracingTier>=D3D12_RAYTRACING_TIER_1_1)break;
   dev.Reset();
  }
  if(!dev)throw std::runtime_error("DXR 1.1 unavailable");
  gpu.As(&memoryAdapter);inspectBudget(true);
  D3D12_COMMAND_QUEUE_DESC desc={};check(dev->CreateCommandQueue(&desc,IID_PPV_ARGS(&queue)));
  if(test&&_wgetenv(L"HASU_GPU_TIMINGS")){
   try{timing.init(*this);}
   catch(const std::exception& e){timing.heap.Reset();logline(string("No GPU counters: ")+e.what());}
  }
  for(auto& f:flights){
   check(dev->CreateCommandAllocator(D3D12_COMMAND_LIST_TYPE_DIRECT,IID_PPV_ARGS(&f.alloc)));
   check(dev->CreateCommandList(0,D3D12_COMMAND_LIST_TYPE_DIRECT,f.alloc.Get(),nullptr,IID_PPV_ARGS(&f.cmd)));
   check(f.cmd->Close());
   f.constants=resource(HEADER,D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
   D3D12_RANGE noRead={};check(f.constants->Map(0,&noRead,&f.mapped));
  }
  alloc=flights[0].alloc;cmd=flights[0].cmd;
  check(dev->CreateFence(0,D3D12_FENCE_FLAG_NONE,IID_PPV_ARGS(&fence)));
  eventHandle=CreateEvent(nullptr,FALSE,FALSE,nullptr);if(!eventHandle)throw std::runtime_error("Cannot create fence event");
  D3D12_DESCRIPTOR_HEAP_DESC hd={D3D12_DESCRIPTOR_HEAP_TYPE_CBV_SRV_UAV,11,D3D12_DESCRIPTOR_HEAP_FLAG_SHADER_VISIBLE,0};
  check(dev->CreateDescriptorHeap(&hd,IID_PPV_ARGS(&heap)));
  step=dev->GetDescriptorHandleIncrementSize(hd.Type);
  D3D12_ROOT_PARAMETER p[10]={};
  p[0].ParameterType=D3D12_ROOT_PARAMETER_TYPE_CBV;
  for(UINT j=0;j<3;j++){
   p[j+1].ParameterType=D3D12_ROOT_PARAMETER_TYPE_SRV;
   p[j+1].Descriptor.ShaderRegister=j;
  }
  p[4].ParameterType=D3D12_ROOT_PARAMETER_TYPE_UAV;p[4].Descriptor.ShaderRegister=3;
  D3D12_DESCRIPTOR_RANGE tables[]={{D3D12_DESCRIPTOR_RANGE_TYPE_UAV,3,0,0,0},{D3D12_DESCRIPTOR_RANGE_TYPE_UAV,2,4,0,0},{D3D12_DESCRIPTOR_RANGE_TYPE_SRV,1,3,0,0},
    {D3D12_DESCRIPTOR_RANGE_TYPE_SRV,1,4,0,0},{D3D12_DESCRIPTOR_RANGE_TYPE_UAV,2,6,0,0}};
  for(int j=0;j<5;j++){p[j+5].ParameterType=D3D12_ROOT_PARAMETER_TYPE_DESCRIPTOR_TABLE;p[j+5].DescriptorTable={1,&tables[j]};}
  D3D12_ROOT_SIGNATURE_DESC sd={10,p};
  ComPtr<ID3DBlob> blob,errors;check(D3D12SerializeRootSignature(&sd,D3D_ROOT_SIGNATURE_VERSION_1,&blob,&errors));
  check(dev->CreateRootSignature(0,blob->GetBufferPointer(),blob->GetBufferSize(),IID_PPV_ARGS(&sig)));
  auto shader=[&](const char *file,ComPtr<ID3D12PipelineState>& pipeline){
   auto code=readfile(file);
   D3D12_COMPUTE_PIPELINE_STATE_DESC info={};info.pRootSignature=sig.Get();info.CS={code.data(),code.size()};
   check(dev->CreateComputePipelineState(&info,IID_PPV_ARGS(&pipeline)));
  };
  shader("campus.cso",light);shader("resolve.cso",resolve);shader("present.cso",present);
  try{shader("campus-gpu.cso",lightGPU);shader("resolve-gpu.cso",resolveGPU);}
  catch(const std::exception& e){logline(string("Texture kernels unavailable: ")+e.what());}
  auto status=NVSDK_NGX_D3D12_Init_with_ProjectID("9d5e1e9f-8323-43b6-913e-68e391b32864",NVSDK_NGX_ENGINE_TYPE_CUSTOM,"1.0",profile.c_str(),dev.Get());
  ngx=NVSDK_NGX_SUCCEED(status);
  int available=0;
  if(ngx&&NVSDK_NGX_SUCCEED(NVSDK_NGX_D3D12_GetCapabilityParameters(&params)))
    params->Get(NVSDK_NGX_Parameter_SuperSampling_Available,&available);
  capable=available!=0;
  logline("NGX Init="+hexcode(status)+" DLSS-SR available="+std::to_string(available));ready=true;
 }
 bool recoverBuild(unsigned index){
  if(FAILED(dev->GetDeviceRemovedReason())||fence->GetCompletedValue()<tick)return false;
  if(recording){
   recording=false;
   if(FAILED(cmd->Close()))return false;
  }
  scene[index]={};
  recent={};
  return true;
 }
 bool build(BYTE *shared,int index){
  retire();
  auto* h=reinterpret_cast<UINT*>(shared);
  const UINT key=index&&h[230]&&!h[225]?h[270]:0;
  inspectBudget(true);
  if(h[226]==2){
   if(!key)return false;
   if(key==recent.key&&recent.page==document)std::swap(scene[1],recent);
   if(key!=scene[1].key||scene[1].page!=document||!scene[1].tlas)return false;
   if(!recent.key||conserve)recent={};
   logline("Reused walk BLAS + TLAS key="+std::to_string(key));
   return true;
  }
  Scene sc;
  UINT count=((UINT*)shared)[224];
  constexpr UINT maxTriangles=(SHARED-MESH)/40;
  constexpr UINT materialAt=MESH+36*maxTriangles;
  const UINT indexed=h[274];
  if(!count||count>maxTriangles||indexed&&(!key||indexed>count*2))
   throw std::runtime_error("Invalid geometry size");
  // The BLAS build owns the temporary geometry. Only the compact first
  // vertex paint table is needed by inline rays after the build fence.
  const UINT offsets[]={0,index?count:((UINT*)shared)[227],index?count:((UINT*)shared)[228],count};
  if(!offsets[1]||offsets[1]>offsets[2]||offsets[2]>count)
   throw std::runtime_error("Invalid live stage ranges");
  sc.count=count;sc.page=document;sc.key=key;sc.glass=h[275];
  if(sc.glass)sc.glassGrid.build(shared+MESH,reinterpret_cast<const UINT*>(shared+materialAt),count,indexed,sc.glass);
  if(index||conserve)recent={};
  if(index&&(conserve||scene[1].page!=document||spare<UINT64(count)*208+640*MiB))
   scene[1]={};
  const UINT bytes=indexed?12*(indexed+count):count*36,paints=count*4;
  Buffer temp=sharedInput;
  if(!temp){
   temp=resource(bytes+paints,D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
   D3D12_RANGE none={};void *p=nullptr;check(temp->Map(0,&none,&p));
   memcpy(p,shared+MESH,bytes);memcpy(static_cast<BYTE*>(p)+bytes,shared+materialAt,paints);
   temp->Unmap(0,nullptr);
  }
  // Under memory pressure build straight from the read-only upload range.
  // The shared geometry region is exclusively owned by this job until the
  // build fence retires. Keep the faster device-local path otherwise.
  Buffer vertices;
  const UINT geometryStart=sharedInput?MESH:0;
  if(!conserve)vertices=resource(bytes,D3D12_RESOURCE_STATE_COPY_DEST);
  const auto points=vertices?vertices->GetGPUVirtualAddress():temp->GetGPUVirtualAddress()+geometryStart;
  sc.materials=resource(paints,D3D12_RESOURCE_STATE_COPY_DEST);
  D3D12_RAYTRACING_GEOMETRY_DESC geo={};
  geo.Type=D3D12_RAYTRACING_GEOMETRY_TYPE_TRIANGLES;geo.Flags=D3D12_RAYTRACING_GEOMETRY_FLAG_OPAQUE;
  geo.Triangles.VertexFormat=DXGI_FORMAT_R32G32B32_FLOAT;
  D3D12_RAYTRACING_INSTANCE_DESC instances[3]={};
  UINT instanceCount=0;
  begin();
  if(vertices)cmd->CopyBufferRegion(vertices.Get(),0,temp.Get(),geometryStart,bytes);
  cmd->CopyBufferRegion(sc.materials.Get(),0,temp.Get(),sharedInput?materialAt:bytes,paints);
  D3D12_RESOURCE_BARRIER ready[2]={};
  ready[0].Transition={sc.materials.Get(),0,D3D12_RESOURCE_STATE_COPY_DEST,READ};
  if(vertices)ready[1].Transition={vertices.Get(),0,D3D12_RESOURCE_STATE_COPY_DEST,READ};
  cmd->ResourceBarrier(vertices?2:1,ready);
  auto buildAS=[&](Buffer& result,bool top,UINT64 instances)->Buffer{
   D3D12_BUILD_RAYTRACING_ACCELERATION_STRUCTURE_DESC d={};auto& in=d.Inputs;
   in.Type=top?D3D12_RAYTRACING_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL:D3D12_RAYTRACING_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL;
   in.Flags=D3D12_RAYTRACING_ACCELERATION_STRUCTURE_BUILD_FLAG_PREFER_FAST_TRACE;
   if(!top)in.Flags|=D3D12_RAYTRACING_ACCELERATION_STRUCTURE_BUILD_FLAG_ALLOW_COMPACTION;
   in.NumDescs=top?instanceCount:1;in.DescsLayout=D3D12_ELEMENTS_LAYOUT_ARRAY;
   if(top)in.InstanceDescs=instances;else in.pGeometryDescs=&geo;
   D3D12_RAYTRACING_ACCELERATION_STRUCTURE_PREBUILD_INFO info={};
   dev->GetRaytracingAccelerationStructurePrebuildInfo(&in,&info);
   auto scratch=resource(info.ScratchDataSizeInBytes,UAV);
   result=resource(info.ResultDataMaxSizeInBytes,AS);
   d.DestAccelerationStructureData=result->GetGPUVirtualAddress();d.ScratchAccelerationStructureData=scratch->GetGPUVirtualAddress();
   cmd->BuildRaytracingAccelerationStructure(&d,0,nullptr);sync();
   return scratch;
  };
  Buffer scratch[3];
  const UINT64 statsBytes=3*sizeof(UINT64);
  auto sizes=resource(statsBytes,UAV);
  auto measured=resource(statsBytes,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
  D3D12_GPU_VIRTUAL_ADDRESS handles[3]={};
  UINT partIndex[3]={};
  UINT64 originalSize=0,finalSize=0;
  for(UINT part=0;part<3;part++){
   const UINT triangles=offsets[part+1]-offsets[part];
   if(!triangles)continue;
   geo.Triangles.VertexCount=indexed?indexed:triangles*3;
   geo.Triangles.VertexBuffer={points+36ull*offsets[part],12};
   if(indexed){
    geo.Triangles.IndexFormat=DXGI_FORMAT_R32_UINT;
    geo.Triangles.IndexCount=triangles*3;
    geo.Triangles.IndexBuffer=points+12ull*indexed;
   }
   scratch[part]=buildAS(sc.blas[part],false,0);
   originalSize+=sc.blas[part]->GetDesc().Width;
   handles[instanceCount]=sc.blas[part]->GetGPUVirtualAddress();
   partIndex[instanceCount++]=part;
  }
  D3D12_RAYTRACING_ACCELERATION_STRUCTURE_POSTBUILD_INFO_DESC post={};
  post.InfoType=D3D12_RAYTRACING_ACCELERATION_STRUCTURE_POSTBUILD_INFO_COMPACTED_SIZE;
  post.DestBuffer=sizes->GetGPUVirtualAddress();
  cmd->EmitRaytracingAccelerationStructurePostbuildInfo(&post,instanceCount,handles);
  barrier(sizes,UAV,D3D12_RESOURCE_STATE_COPY_SOURCE);
  cmd->CopyBufferRegion(measured.Get(),0,sizes.Get(),0,instanceCount*sizeof(UINT64));
  submit();
  // submit(false) retired the build fence. Compaction copies the AS,
  // not its source mesh, so it needn't coexist with the vertex buffer.
  vertices.Reset();temp.Reset();sizes.Reset();
  for(auto& buf:scratch)buf.Reset();
  UINT64* actual=nullptr;D3D12_RANGE read={0,instanceCount*sizeof(UINT64)},none={};
  check(measured->Map(0,&read,reinterpret_cast<void**>(&actual)));
  UINT64 compactBytes[3]={};
  memcpy(compactBytes,actual,instanceCount*sizeof(UINT64));measured->Unmap(0,&none);measured.Reset();
  Buffer uncompressed[3];
  begin();
  for(UINT j=0;j<instanceCount;j++){
   const UINT part=partIndex[j];
   auto& result=sc.blas[part];
   const UINT64 bytes=(compactBytes[j]+255)&~255ull;
   // Keep the source alive until the compact copy and dependent TLAS finish.
   if(bytes&&bytes<result->GetDesc().Width){
    auto packed=resource(bytes,AS);
    cmd->CopyRaytracingAccelerationStructure(packed->GetGPUVirtualAddress(),result->GetGPUVirtualAddress(),
     D3D12_RAYTRACING_ACCELERATION_STRUCTURE_COPY_MODE_COMPACT);
    uncompressed[part]=std::move(result);result=std::move(packed);
   }
   finalSize+=result->GetDesc().Width;
   auto& instance=instances[j];
   instance.InstanceMask=1u<<part;
   instance.InstanceID=offsets[part];
   instance.Transform[0][0]=instance.Transform[1][1]=instance.Transform[2][2]=1;
   instance.AccelerationStructure=result->GetGPUVirtualAddress();
  }
  sync();
  logline("BLAS bytes "+std::to_string(originalSize)+" -> "+std::to_string(finalSize));
  auto inst=resource(sizeof(instances),D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
  upload(inst,(BYTE*)instances,sizeof(instances));
  auto st=buildAS(sc.tlas,true,inst->GetGPUVirtualAddress());submit();
  if(index&&scene[1].key&&!conserve)recent=std::move(scene[1]);
  scene[index]=std::move(sc);
  for(auto& buf:uncompressed)buf.Reset();
  st.Reset();inst.Reset();
  if(test)logline("DXR build input="+std::to_string(bytes+paints)+" retained materials="+
    std::to_string(paints)+" indexed vertices="+std::to_string(indexed)+
    " direct upload bytes="+std::to_string(conserve?bytes:0));
  inspectBudget(true);
  logline("DXR scene "+std::to_string(index)+" BLAS + TLAS built, triangles="+std::to_string(count));
  if(!index)logline("DXR instances: common="+std::to_string(offsets[1])+" closed="+
    std::to_string(offsets[2]-offsets[1])+" open="+std::to_string(count-offsets[2]));
  return true;
 }
 // No extra full-resolution surfaces for campus, rooms, or static walks.
 // Retire outstanding lists before reusing their shader-visible descriptors.
 void motionViews(bool enable){
  auto handle=heap->GetCPUDescriptorHandleForHeapStart();handle.ptr+=9*step;
  auto view=[&](Buffer& target,DXGI_FORMAT fmt){
   target.Reset();
   if(enable)target=resource(w,UAV,D3D12_HEAP_TYPE_DEFAULT,h,fmt);
   D3D12_UNORDERED_ACCESS_VIEW_DESC desc={};
   desc.ViewDimension=D3D12_UAV_DIMENSION_TEXTURE2D;desc.Format=fmt;
   dev->CreateUnorderedAccessView(target.Get(),nullptr,&desc,handle);handle.ptr+=step;
  };
  view(movingRange,DXGI_FORMAT_R16_FLOAT);
  view(currentBias,DXGI_FORMAT_R8_UNORM);
 }
 void resize(UINT width,UINT height,UINT targetX,UINT targetY,bool sr){
  if(w==width&&h==height&&ow==targetX&&oh==targetY&&sr==bool(dlss)&&direct==surface.enabled)return;
  retire();unmap();
  direct=surface.enabled;pitch=direct?((targetX+63)&~63u):targetX;
  if(dlss)NVSDK_NGX_D3D12_ReleaseFeature(dlss);
  dlss=nullptr;
  w=width;h=height;ow=targetX;oh=targetY;
  motionViews(false);
  // All frame lists have retired, the old feature is detached and its
  // descriptors will be rewritten before the next dispatch. Free the
  // old set first even on a change between DLAA and DLSS at equal output.
  for(auto& image:tex)image.Reset();
  output.Reset();readback.Reset();staging.Reset();input.Reset();
  logline("Render "+std::to_string(w)+"x"+std::to_string(h)+" -> "+std::to_string(ow)+"x"+std::to_string(oh));
  auto handle=heap->GetCPUDescriptorHandleForHeapStart();
  for(UINT i=0;i<6;i++){
   DXGI_FORMAT fmt=i==1?DXGI_FORMAT_R32_FLOAT:i==2?DXGI_FORMAT_R16G16_FLOAT:DXGI_FORMAT_R16G16B16A16_FLOAT;
   tex[i]=resource(i==5?ow:w,UAV,D3D12_HEAP_TYPE_DEFAULT,i==5?oh:h,fmt);
   if(i<5){dev->CreateUnorderedAccessView(tex[i].Get(),nullptr,nullptr,handle);handle.ptr+=step;}
  }
  dev->CreateShaderResourceView(tex[5].Get(),nullptr,handle);handle.ptr+=step;
  dev->CreateShaderResourceView(tex[0].Get(),nullptr,handle);
  output=resource(4*pitch*oh+4,UAV);
  if(!direct){
   readback=resource(4*ow*oh+4,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
   check(readback->Map(0,nullptr,&mappedReadback));
  }
  if(sr){
   if(!capable)throw FeatureError("DLSS unavailable");
   NVSDK_NGX_DLSS_Create_Params cfg={};
   cfg.Feature.InWidth=w;cfg.Feature.InHeight=h;cfg.Feature.InTargetWidth=ow;cfg.Feature.InTargetHeight=oh;
   cfg.Feature.InPerfQualityValue=(w==ow&&h==oh)?NVSDK_NGX_PerfQuality_Value_DLAA:NVSDK_NGX_PerfQuality_Value_MaxQuality;
   // NGX describes its linear FP16 input here (resolve can reach 1.18).
   // The display transfer is applied only by finish(), after reconstruction.
   cfg.InFeatureCreateFlags=NVSDK_NGX_DLSS_Feature_Flags_MVLowRes|NVSDK_NGX_DLSS_Feature_Flags_IsHDR;
   begin();auto result=NGX_D3D12_CREATE_DLSS_EXT(cmd.Get(),1,1,&dlss,params,&cfg);submit();
   logline(string(w==ow?"NGX Create DLAA=":"NGX Create DLSS Quality=")+hexcode(result));
   if(!NVSDK_NGX_SUCCEED(result)||!dlss)throw FeatureError("DLSS creation failed");
  }
 }
 // Compare integers in both planes. This is the first-use guard and the
 // full-frame regression probe, never part of steady-state rendering.
 void verifyPlanes(const Pair& pair,const BYTE* bytes,UINT width,UINT height){
  const UINT pitch=(width*4+255)&~255u;
  const UINT64 count=UINT64(pitch)*height*2;
  auto audit=resource(count,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
  D3D12_TEXTURE_COPY_LOCATION dst={},src={};
  dst.pResource=audit.Get();dst.Type=D3D12_TEXTURE_COPY_TYPE_PLACED_FOOTPRINT;
  dst.PlacedFootprint.Footprint={DXGI_FORMAT_R8G8B8A8_TYPELESS,width,height*2,1,pitch};
  src.pResource=pair->image.Get();src.Type=D3D12_TEXTURE_COPY_TYPE_SUBRESOURCE_INDEX;
  begin();
  for(UINT j=0;j<2;j++){
   UINT y=(j+1)*h-height;
   D3D12_BOX box={0,y,0,width,y+height,1};
   cmd->CopyTextureRegion(&dst,0,j*height,0,&src,&box);
  }
  submit();
  void* data;check(audit->Map(0,nullptr,&data));
  bool ok=true;
  for(UINT j=0;j<2&&ok;j++)for(UINT y=0;y<height;y++){
   auto got=static_cast<const BYTE*>(data)+(j*height+height-1-y)*pitch;
   auto expected=bytes+(j*height+y)*width*4;
   if(memcmp(got,expected,width*4)){
    if(test)logline("Texture mismatch "+std::to_string(j)+" row="+std::to_string(y)+" got="+
     hexcode(*(const UINT*)got)+" expected="+hexcode(*(const UINT*)expected));
    ok=false;break;
   }
  }
  D3D12_RANGE none={};audit->Unmap(0,&none);
  if(!ok)throw TextureError("GPU texture bytes changed");
  logline("Verified GPU texture "+std::to_string(width*height*8)+" bytes");
 }
 // Optional --test audit. Render both backends with the SAME constants
 // and TLAS. Compare the exact three surfaces consumed by NGX, excluding
 // padding. No second evaluation of the temporal model is performed.
 struct ResolvedAudit {
  Buffer upload,side[2];
  D3D12_PLACED_SUBRESOURCE_FOOTPRINT at[3]={};
  UINT64 bytes=0;
  void init(Renderer& r,BYTE* data,UINT size){
   upload=r.resource(size,D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
   r.upload(upload,data,size);
   for(int i=0;i<3;i++){
    auto desc=r.tex[i]->GetDesc();
    UINT64 base=(bytes+511)&~511ULL,span=0;
    r.dev->GetCopyableFootprints(&desc,0,1,base,&at[i],nullptr,nullptr,&span);
    bytes=base+span;
   }
   for(auto& a:side)a=r.resource(bytes,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
  }
  void record(Renderer& r,int which){
   for(int i=0;i<3;i++){
    auto& tex=r.tex[i];
    r.barrier(tex,UAV,D3D12_RESOURCE_STATE_COPY_SOURCE);
    D3D12_TEXTURE_COPY_LOCATION src={},dst={};
    src.pResource=tex.Get();src.Type=D3D12_TEXTURE_COPY_TYPE_SUBRESOURCE_INDEX;
    dst.pResource=side[which].Get();dst.Type=D3D12_TEXTURE_COPY_TYPE_PLACED_FOOTPRINT;
    dst.PlacedFootprint=at[i];
    r.cmd->CopyTextureRegion(&dst,0,0,0,&src,nullptr);
    r.barrier(tex,D3D12_RESOURCE_STATE_COPY_SOURCE,UAV);
   }
   r.sync();
  }
  void verify(Renderer& r){
   r.retire();
   void* left=nullptr;void* right=nullptr;
   check(side[0]->Map(0,nullptr,&left));check(side[1]->Map(0,nullptr,&right));
   UINT64 changed[3]={};
   for(int i=0;i<3;i++)for(UINT j=0;j<r.h;j++){
    UINT64 off=at[i].Offset+UINT64(j)*at[i].Footprint.RowPitch;
    auto a=(BYTE*)left+off,b=(BYTE*)right+off;
    UINT count=r.w*(i?4:8);
    if(memcmp(a,b,count))for(UINT k=0;k<count;k++)changed[i]+=a[k]!=b[k];
   }
   D3D12_RANGE noWrite={};for(auto& a:side)a->Unmap(0,&noWrite);
   logline("Shading bytes changed "+std::to_string(changed[0])+" "+std::to_string(changed[1])+" "+std::to_string(changed[2]));
   if(changed[0]||changed[1]||changed[2])throw TextureError("Different lighting inputs");
  }
 };
 void draw(BYTE *shared,const Pair& pair){
  if(pair)nextFlight();else retire();
  UINT data[8];memcpy(data,shared,sizeof(data));
  if(!data[0]||!data[1]||!data[2]||!data[3]||UINT64(data[0])*data[1]>(OUT_OFFSET-2*HEADER)/8||UINT64(data[2])*data[3]>(MESH-OUT_OFFSET)/4)
    throw std::runtime_error("Invalid resolution");
  auto& sc=scene[sceneIndex((UINT*)shared)]; if(!sc.tlas)throw std::runtime_error("Scene unavailable");
  if(timing.heap)timing.collect(active,reinterpret_cast<float*>(shared)+276);
  if(surface.enabled){
   try{
    surface.prepare(queue.Get(),data[2],data[3],reinterpret_cast<float*>(shared)+236,[this]{retire();});
   }
   catch(const std::exception& e){surface.disable();logline(string("WebGL fallback: ")+e.what());}
  }
  resize(data[0],data[1],data[2],data[3],data[7]!=0);
  auto* header=reinterpret_cast<UINT*>(shared);
  header[232]=pitch;header[233]=0;header[234]=direct;
  // Persist this with the BLAS, including cache hits and the campus slot.
  header[275]=sc.glass;
  if(sc.glass)memcpy(header+480,&sc.glassGrid,sizeof(sc.glassGrid));
  const bool moving=header[260]!=0;
  if(moving!=bool(currentBias)){
   retire();motionViews(moving);header[261]=0;
  }
  const UINT bytes=HEADER+w*h*8;
  if(header[1023]!=bank)throw std::runtime_error("Unexpected input bank");
  auto& slot=flights[active];
  const auto shaderRead=READ|D3D12_RESOURCE_STATE_VERTEX_AND_CONSTANT_BUFFER;
  const bool compare=test&&pair&&header[258]==w&&header[259]==h;
  if((!pair||compare)&&!input)input=resource(bytes,D3D12_RESOURCE_STATE_COPY_DEST);
  if(!pair&&!sharedInput&&!staging){
   staging=resource(bytes,D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
   D3D12_RANGE noRead={};check(staging->Map(0,&noRead,&mappedUpload));
  }
  auto constants=(pair?slot.constants:input)->GetGPUVirtualAddress();
  const auto srvOffset=step*(7+active);
  if(bank&&(!pair||compare))memcpy(shared+bank,shared,HEADER);
  if(pair){
   if(!lightGPU||!resolveGPU||pair->w!=w||pair->h!=h||pair->stamp!=header[257])
     throw TextureError("Frame format changed");
   check(queue->Wait(pair->ready.Get(),pair->value));
   if(header[258]){
    const UINT x=header[258],y=header[259];
    if(x>w||!y||y>h)throw TextureError("Bad validation size");
    verifyPlanes(pair,shared+bank+HEADER,x,y);
   }
   slot.texture=pair;
   memcpy(slot.mapped,shared,HEADER);
   auto view=heap->GetCPUDescriptorHandleForHeapStart();view.ptr+=srvOffset;
   D3D12_SHADER_RESOURCE_VIEW_DESC desc={};
   desc.Format=DXGI_FORMAT_R8G8B8A8_UINT;
   desc.ViewDimension=D3D12_SRV_DIMENSION_TEXTURE2D;desc.Texture2D.MipLevels=1;
   desc.Shader4ComponentMapping=D3D12_DEFAULT_SHADER_4_COMPONENT_MAPPING;
   dev->CreateShaderResourceView(pair->image.Get(),&desc,view);
   // Simultaneous-access textures promote from COMMON and decay on completion.
   begin();
  }else{
   if(!sharedInput)memcpy(mappedUpload,shared,bytes);
   begin();
   if(sharedInput)cmd->CopyBufferRegion(input.Get(),0,sharedInput.Get(),bank,bytes);
   else cmd->CopyResource(input.Get(),staging.Get());
   barrier(input,D3D12_RESOURCE_STATE_COPY_DEST,shaderRead);
  }
  auto bind=[&](){
   ID3D12DescriptorHeap* list[]={heap.Get()};cmd->SetDescriptorHeaps(1,list);
   cmd->SetComputeRootSignature(sig.Get());
   cmd->SetComputeRootConstantBufferView(0,constants);
   if(!pair||compare)cmd->SetComputeRootShaderResourceView(1,input->GetGPUVirtualAddress()+HEADER);
   cmd->SetComputeRootShaderResourceView(2,sc.tlas->GetGPUVirtualAddress());
   cmd->SetComputeRootShaderResourceView(3,sc.materials->GetGPUVirtualAddress());
   cmd->SetComputeRootUnorderedAccessView(4,output->GetGPUVirtualAddress());
   auto handle=heap->GetGPUDescriptorHandleForHeapStart();
   cmd->SetComputeRootDescriptorTable(5,handle);handle.ptr+=step*3;
   cmd->SetComputeRootDescriptorTable(6,handle);handle.ptr+=step*(dlss?2:3);
   cmd->SetComputeRootDescriptorTable(7,handle);
   if(pair){
    auto image=heap->GetGPUDescriptorHandleForHeapStart();image.ptr+=srvOffset;
    cmd->SetComputeRootDescriptorTable(8,image);
   }
    auto motion=heap->GetGPUDescriptorHandleForHeapStart();motion.ptr+=9*step;
    cmd->SetComputeRootDescriptorTable(9,motion);
  };
  bind();
  auto shade=[&](bool gpu){
   if(timing.heap&&(!compare||gpu))timing.mark(*this,0);
   cmd->SetPipelineState(gpu?lightGPU.Get():light.Get());cmd->Dispatch((w+7)/8,(h+7)/8,1);sync();
   if(timing.heap&&(!compare||gpu))timing.mark(*this,1);
   cmd->SetPipelineState(gpu?resolveGPU.Get():resolve.Get());cmd->Dispatch((w+7)/8,(h+7)/8,1);
  };
  ResolvedAudit audit;
  if(compare){
   audit.init(*this,shared+bank,bytes);
   cmd->CopyResource(input.Get(),audit.upload.Get());
   barrier(input,D3D12_RESOURCE_STATE_COPY_DEST,shaderRead);
   shade(false);audit.record(*this,0);
   barrier(input,shaderRead,D3D12_RESOURCE_STATE_COPY_DEST);
  }
  shade(!!pair);
  if(compare)audit.record(*this,1);
  D3D12_RESOURCE_BARRIER readyForResolve[5]={};
  for(int i=0;i<3;i++)readyForResolve[i].Transition={tex[i].Get(),D3D12_RESOURCE_BARRIER_ALL_SUBRESOURCES,UAV,READ};
  if(moving){
   readyForResolve[3].Transition={currentBias.Get(),D3D12_RESOURCE_BARRIER_ALL_SUBRESOURCES,UAV,READ};
   readyForResolve[4].Type=D3D12_RESOURCE_BARRIER_TYPE_UAV;
   readyForResolve[4].UAV.pResource=movingRange.Get();
  }
  cmd->ResourceBarrier(moving?5:3,readyForResolve);
  if(timing.heap)timing.mark(*this,2);
  if(dlss){
   NVSDK_NGX_D3D12_DLSS_Eval_Params ev={};
   ev.Feature.pInColor=tex[0].Get();ev.Feature.pInOutput=tex[5].Get();
   ev.pInDepth=tex[1].Get();ev.pInMotionVectors=tex[2].Get();
   if(moving)ev.pInBiasCurrentColorMask=currentBias.Get();
   float* f=(float*)shared;ev.InJitterOffsetX=-f[20];ev.InJitterOffsetY=-f[21];ev.InReset=data[5]!=0;
   ev.InRenderSubrectDimensions={w,h};ev.InMVScaleX=ev.InMVScaleY=1;
   ev.InPreExposure=ev.InExposureScale=1;ev.InFrameTimeDeltaInMsec=f[22];
   auto result=NGX_D3D12_EVALUATE_DLSS_EXT(cmd.Get(),dlss,params,&ev);
   if(!evals||data[4]==0||!NVSDK_NGX_SUCCEED(result))logline(string(w==ow?"NGX Evaluate DLAA=":"NGX Evaluate DLSS Quality=")+hexcode(result));
   if(!NVSDK_NGX_SUCCEED(result)){submit();throw FeatureError("DLSS evaluation failed");}
   evals++;barrier(tex[5],UAV,READ);bind();
  }
  if(timing.heap)timing.mark(*this,3);
  cmd->SetPipelineState(present.Get());cmd->Dispatch((ow+7)/8,(oh+7)/8,1);
  // Return the working set to its initial state together.
  D3D12_RESOURCE_BARRIER finish[7]={};
  UINT n=0;
  auto move=[&](Buffer& b,D3D12_RESOURCE_STATES from,D3D12_RESOURCE_STATES to){
   finish[n++].Transition={b.Get(),D3D12_RESOURCE_BARRIER_ALL_SUBRESOURCES,from,to};
  };
  if(!pair)move(input,shaderRead,D3D12_RESOURCE_STATE_COPY_DEST);
  if(dlss)move(tex[5],READ,UAV);
  if(moving)move(currentBias,READ,UAV);
  for(int i=0;i<3;i++)move(tex[i],READ,UAV);
  move(output,UAV,D3D12_RESOURCE_STATE_COPY_SOURCE);
  cmd->ResourceBarrier(n,finish);
  if(direct)surface.copy(cmd.Get(),output.Get(),pitch);
  else cmd->CopyResource(readback.Get(),output.Get());
  barrier(output,D3D12_RESOURCE_STATE_COPY_SOURCE,UAV);
  if(timing.heap)timing.mark(*this,4);
  // The first mapped upload may follow thousands of texture frames. Its
  // source still overlaps the live JS header until we select a private bank.
  submit(direct,!pair&&sharedInput&&bank==0);
  sc.lastFence=tick;sc.lastSeen=GetTickCount64();
  if(compare)audit.verify(*this);
  if(!pair&&test&&header[256])verifyCopy(shared+bank,bytes);
  // Each subsequent mapped upload uses its own header. retire() on entry
  // guarantees the opposite bank is free when this reply reaches JS.
  if(!pair&&sharedInput){bank=bank==SHARED?HEADER:SHARED;header[1023]=bank;}
  if(!direct){
   memcpy(shared+OUT_OFFSET,mappedReadback,ow*oh*4);
   ((UINT*)shared)[231]=((UINT*)mappedReadback)[ow*oh];
  }
  ++frames;if(frames==1||frames%300==0)stats();
 }
 void unmap(){
  if(mappedUpload){staging->Unmap(0,nullptr);mappedUpload=nullptr;}
  if(mappedReadback){
   D3D12_RANGE none={};readback->Unmap(0,&none);mappedReadback=nullptr;
  }
 }
 void stats(){logline("DXR frames="+std::to_string(frames)+"  DLSS evaluations="+std::to_string(evals));}
 ~Renderer(){
  if(fence&&eventHandle)try{retire();}catch(...){}
  unmap();
  for(auto& f:flights)if(f.mapped)f.constants->Unmap(0,nullptr);
  if(dlss)NVSDK_NGX_D3D12_ReleaseFeature(dlss);
  if(params)NVSDK_NGX_D3D12_DestroyParameters(params);
  if(ngx)NVSDK_NGX_D3D12_Shutdown1(dev.Get());
  if(eventHandle)CloseHandle(eventHandle);
 }
};
