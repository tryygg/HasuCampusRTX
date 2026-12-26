#pragma once
#include <d3d12.h>
#include <dxgi1_6.h>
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
 bool recording=false;
 NativeSurface surface;
 std::atomic<unsigned> epoch{0};
 unsigned jobEpoch=0;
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
 ComPtr<ID3D12PipelineState> light,resolve,present;
 UINT step=0,w=0,h=0,ow=0,oh=0;
 UINT64 tick=0,frames=0,evals=0;
 HANDLE eventHandle=nullptr;
 Buffer tex[6],staging,input,output,readback;
 struct Scene { Buffer vertices,blas[3],tlas; UINT count=0; } scene[2];
 NVSDK_NGX_Parameter *params=nullptr;
 NVSDK_NGX_Handle *dlss=nullptr;
 bool ngx=false,ready=false,capable=false;
 // A composited frame is complete from the producer's perspective after
 // Present is queued. Wait only at the next allocator/staging reuse point.
 void retire(){
  if(!tick)return;
  if(fence->GetCompletedValue()<tick){
   check(fence->SetEventOnCompletion(tick,eventHandle));
   if(WaitForSingleObject(eventHandle,15000)!=WAIT_OBJECT_0)throw std::runtime_error("GPU timeout");
  }
  check(dev->GetDeviceRemovedReason());
 }
 void begin(){
  check(alloc->Reset()); check(cmd->Reset(alloc.Get(),nullptr));recording=true;
 }
 void submit(bool flip=false){
  check(cmd->Close());recording=false;
  ID3D12CommandList* arr[]={cmd.Get()};
  queue->ExecuteCommandLists(1,arr);
  HRESULT frameStatus=S_OK;
  if(flip&&!stale())frameStatus=surface.swap->Present(0,0);
  check(queue->Signal(fence.Get(),++tick));
  if(!flip||FAILED(frameStatus)||!frames)retire();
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
 // The mapping handle belongs to WebView2. Keep its owner alive until the
 // last submission retires. A failure here only selects the staging path.
 HANDLE uploadMapping=nullptr;
 ComPtr<ID3D12Heap> mappedHeap;
 Buffer sharedInput;
 UINT bank=0;
 void connectUpload(){
  auto handle=uploadMapping;
  uploadMapping=nullptr;
  if(!handle)return;
  try{
   ComPtr<ID3D12Heap> imported;
   check(dev->OpenExistingHeapFromFileMapping(handle,IID_PPV_ARGS(&imported)));
   auto caps=imported->GetDesc();
   if(caps.SizeInBytes<SHARED+OUT_OFFSET)throw std::runtime_error("Unexpected heap size");
   D3D12_RESOURCE_DESC d={};
   d.Dimension=D3D12_RESOURCE_DIMENSION_BUFFER;d.Layout=D3D12_TEXTURE_LAYOUT_ROW_MAJOR;
   d.Height=d.DepthOrArraySize=d.MipLevels=d.SampleDesc.Count=1;
   d.Width=SHARED+OUT_OFFSET;
   if(caps.Flags&D3D12_HEAP_FLAG_SHARED_CROSS_ADAPTER)d.Flags=D3D12_RESOURCE_FLAG_ALLOW_CROSS_ADAPTER;
   check(dev->CreatePlacedResource(imported.Get(),0,&d,D3D12_RESOURCE_STATE_GENERIC_READ,
                                  nullptr,IID_PPV_ARGS(&sharedInput)));
   mappedHeap=std::move(imported);
   logline("WebView2 mapped input, two D3D12 upload banks");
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
  D3D12_COMMAND_QUEUE_DESC desc={};check(dev->CreateCommandQueue(&desc,IID_PPV_ARGS(&queue)));
  check(dev->CreateCommandAllocator(D3D12_COMMAND_LIST_TYPE_DIRECT,IID_PPV_ARGS(&alloc)));
  check(dev->CreateCommandList(0,D3D12_COMMAND_LIST_TYPE_DIRECT,alloc.Get(),nullptr,IID_PPV_ARGS(&cmd)));
  check(cmd->Close());
  check(dev->CreateFence(0,D3D12_FENCE_FLAG_NONE,IID_PPV_ARGS(&fence)));
  eventHandle=CreateEvent(nullptr,FALSE,FALSE,nullptr);if(!eventHandle)throw std::runtime_error("Cannot create fence event");
  D3D12_DESCRIPTOR_HEAP_DESC hd={D3D12_DESCRIPTOR_HEAP_TYPE_CBV_SRV_UAV,7,D3D12_DESCRIPTOR_HEAP_FLAG_SHADER_VISIBLE,0};
  check(dev->CreateDescriptorHeap(&hd,IID_PPV_ARGS(&heap)));
  step=dev->GetDescriptorHandleIncrementSize(hd.Type);
  D3D12_ROOT_PARAMETER p[8]={};
  p[0].ParameterType=D3D12_ROOT_PARAMETER_TYPE_CBV;
  for(UINT j=0;j<3;j++){
   p[j+1].ParameterType=D3D12_ROOT_PARAMETER_TYPE_SRV;
   p[j+1].Descriptor.ShaderRegister=j;
  }
  p[4].ParameterType=D3D12_ROOT_PARAMETER_TYPE_UAV;p[4].Descriptor.ShaderRegister=3;
  D3D12_DESCRIPTOR_RANGE tables[]={{D3D12_DESCRIPTOR_RANGE_TYPE_UAV,3,0,0,0},{D3D12_DESCRIPTOR_RANGE_TYPE_UAV,2,4,0,0},{D3D12_DESCRIPTOR_RANGE_TYPE_SRV,1,3,0,0}};
  for(int j=0;j<3;j++){p[j+5].ParameterType=D3D12_ROOT_PARAMETER_TYPE_DESCRIPTOR_TABLE;p[j+5].DescriptorTable={1,&tables[j]};}
  D3D12_ROOT_SIGNATURE_DESC sd={8,p};
  ComPtr<ID3DBlob> blob,errors;check(D3D12SerializeRootSignature(&sd,D3D_ROOT_SIGNATURE_VERSION_1,&blob,&errors));
  check(dev->CreateRootSignature(0,blob->GetBufferPointer(),blob->GetBufferSize(),IID_PPV_ARGS(&sig)));
  auto shader=[&](const char *file,ComPtr<ID3D12PipelineState>& pipeline){
   auto code=readfile(file);
   D3D12_COMPUTE_PIPELINE_STATE_DESC info={};info.pRootSignature=sig.Get();info.CS={code.data(),code.size()};
   check(dev->CreateComputePipelineState(&info,IID_PPV_ARGS(&pipeline)));
  };
  shader("campus.cso",light);shader("resolve.cso",resolve);shader("present.cso",present);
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
  return true;
 }
 void build(BYTE *shared,int index){
  retire();
  Scene sc;
  UINT count=((UINT*)shared)[224];
  if(!count||count>(SHARED-MESH)/48)throw std::runtime_error("Invalid geometry size");
  // One vertex buffer. Each BLAS owns a contiguous subrange. The instance
  // ID supplies the global triangle offset for material lookups in HLSL.
  const UINT offsets[]={0,index?count:((UINT*)shared)[227],index?count:((UINT*)shared)[228],count};
  if(!offsets[1]||offsets[1]>offsets[2]||offsets[2]>count)
   throw std::runtime_error("Invalid live stage ranges");
  sc.count=count;
  UINT bytes=count*48;
  Buffer temp=sharedInput;
  if(!temp){
   temp=resource(bytes,D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
   upload(temp,shared+MESH,bytes);
  }
  sc.vertices=resource(bytes,D3D12_RESOURCE_STATE_COPY_DEST);
  D3D12_RAYTRACING_GEOMETRY_DESC geo={};
  geo.Type=D3D12_RAYTRACING_GEOMETRY_TYPE_TRIANGLES;geo.Flags=D3D12_RAYTRACING_GEOMETRY_FLAG_OPAQUE;
  geo.Triangles.VertexFormat=DXGI_FORMAT_R32G32B32_FLOAT;
  D3D12_RAYTRACING_INSTANCE_DESC instances[3]={};
  UINT instanceCount=0;
  begin();cmd->CopyBufferRegion(sc.vertices.Get(),0,temp.Get(),sharedInput?MESH:0,bytes);
  barrier(sc.vertices,D3D12_RESOURCE_STATE_COPY_DEST,READ);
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
   geo.Triangles.VertexCount=triangles*3;
   geo.Triangles.VertexBuffer={sc.vertices->GetGPUVirtualAddress()+48ull*offsets[part],16};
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
  temp.Reset();
  for(auto& buf:scratch)buf.Reset();
  UINT64* actual=nullptr;D3D12_RANGE read={0,instanceCount*sizeof(UINT64)},none={};
  check(measured->Map(0,&read,reinterpret_cast<void**>(&actual)));
  UINT64 compactBytes[3]={};
  memcpy(compactBytes,actual,instanceCount*sizeof(UINT64));measured->Unmap(0,&none);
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
  scene[index]=std::move(sc);
  logline("DXR scene "+std::to_string(index)+" BLAS + TLAS built, triangles="+std::to_string(count));
  if(!index)logline("DXR instances: common="+std::to_string(offsets[1])+" closed="+
    std::to_string(offsets[2]-offsets[1])+" open="+std::to_string(count-offsets[2]));
 }
 void resize(UINT width,UINT height,UINT targetX,UINT targetY,bool sr){
  if(w==width&&h==height&&ow==targetX&&oh==targetY&&sr==bool(dlss)&&direct==surface.enabled)return;
  unmap();
  direct=surface.enabled;pitch=direct?((targetX+63)&~63u):targetX;
  if(dlss)NVSDK_NGX_D3D12_ReleaseFeature(dlss);
  dlss=nullptr;
  w=width;h=height;ow=targetX;oh=targetY;
  logline("Render "+std::to_string(w)+"x"+std::to_string(h)+" -> "+std::to_string(ow)+"x"+std::to_string(oh));
  auto handle=heap->GetCPUDescriptorHandleForHeapStart();
  for(UINT i=0;i<6;i++){
   DXGI_FORMAT fmt=i==1?DXGI_FORMAT_R32_FLOAT:i==2?DXGI_FORMAT_R16G16_FLOAT:DXGI_FORMAT_R16G16B16A16_FLOAT;
   tex[i]=resource(i==5?ow:w,UAV,D3D12_HEAP_TYPE_DEFAULT,i==5?oh:h,fmt);
   if(i<5){dev->CreateUnorderedAccessView(tex[i].Get(),nullptr,nullptr,handle);handle.ptr+=step;}
  }
  dev->CreateShaderResourceView(tex[5].Get(),nullptr,handle);handle.ptr+=step;
  dev->CreateShaderResourceView(tex[0].Get(),nullptr,handle);
  if(!sharedInput)staging=resource(HEADER+8*w*h,D3D12_RESOURCE_STATE_GENERIC_READ,D3D12_HEAP_TYPE_UPLOAD);
  input=resource(HEADER+8*w*h,D3D12_RESOURCE_STATE_COPY_DEST);
  output=resource(4*pitch*oh+4,UAV);
  D3D12_RANGE noRead={};
  if(staging)check(staging->Map(0,&noRead,&mappedUpload));
  readback.Reset();
  if(!direct){
   readback=resource(4*ow*oh+4,D3D12_RESOURCE_STATE_COPY_DEST,D3D12_HEAP_TYPE_READBACK);
   check(readback->Map(0,nullptr,&mappedReadback));
  }
  if(sr){
   if(!capable)throw FeatureError("DLSS unavailable");
   NVSDK_NGX_DLSS_Create_Params cfg={};
   cfg.Feature.InWidth=w;cfg.Feature.InHeight=h;cfg.Feature.InTargetWidth=ow;cfg.Feature.InTargetHeight=oh;
   cfg.Feature.InPerfQualityValue=(w==ow&&h==oh)?NVSDK_NGX_PerfQuality_Value_DLAA:NVSDK_NGX_PerfQuality_Value_MaxQuality;
   cfg.InFeatureCreateFlags=NVSDK_NGX_DLSS_Feature_Flags_MVLowRes|NVSDK_NGX_DLSS_Feature_Flags_IsHDR;
   begin();auto result=NGX_D3D12_CREATE_DLSS_EXT(cmd.Get(),1,1,&dlss,params,&cfg);submit();
   logline(string(w==ow?"NGX Create DLAA=":"NGX Create DLSS Quality=")+hexcode(result));
   if(!NVSDK_NGX_SUCCEED(result)||!dlss)throw FeatureError("DLSS creation failed");
  }
 }
 void draw(BYTE *shared){
  retire();
  UINT data[8];memcpy(data,shared,sizeof(data));
  if(!data[0]||!data[1]||!data[2]||!data[3]||UINT64(data[0])*data[1]>(OUT_OFFSET-2*HEADER)/8||UINT64(data[2])*data[3]>(MESH-OUT_OFFSET)/4)
    throw std::runtime_error("Invalid resolution");
  auto& sc=scene[((UINT*)shared)[225]?1:0]; if(!sc.tlas)throw std::runtime_error("Scene unavailable");
  if(surface.enabled){
   try{surface.prepare(queue.Get(),data[2],data[3],reinterpret_cast<float*>(shared)+236);}
   catch(const std::exception& e){surface.disable();logline(string("WebGL fallback: ")+e.what());}
  }
  resize(data[0],data[1],data[2],data[3],data[7]!=0);
  auto* header=reinterpret_cast<UINT*>(shared);
  header[232]=pitch;header[233]=direct&&surface.hdr;header[234]=direct;
  const UINT bytes=HEADER+w*h*8;
  if(header[1023]!=bank)throw std::runtime_error("Unexpected input bank");
  if(bank)memcpy(shared+bank,shared,HEADER);
  if(!sharedInput)memcpy(mappedUpload,shared,bytes);
  begin();
  if(sharedInput)cmd->CopyBufferRegion(input.Get(),0,sharedInput.Get(),bank,bytes);
  else cmd->CopyResource(input.Get(),staging.Get());
  const auto shaderRead=READ|D3D12_RESOURCE_STATE_VERTEX_AND_CONSTANT_BUFFER;
  barrier(input,D3D12_RESOURCE_STATE_COPY_DEST,shaderRead);
  auto bind=[&](){
   ID3D12DescriptorHeap* list[]={heap.Get()};cmd->SetDescriptorHeaps(1,list);
   cmd->SetComputeRootSignature(sig.Get());
   cmd->SetComputeRootConstantBufferView(0,input->GetGPUVirtualAddress());
   cmd->SetComputeRootShaderResourceView(1,input->GetGPUVirtualAddress()+HEADER);
   cmd->SetComputeRootShaderResourceView(2,sc.tlas->GetGPUVirtualAddress());
   cmd->SetComputeRootShaderResourceView(3,sc.vertices->GetGPUVirtualAddress());
   cmd->SetComputeRootUnorderedAccessView(4,output->GetGPUVirtualAddress());
   auto handle=heap->GetGPUDescriptorHandleForHeapStart();
   cmd->SetComputeRootDescriptorTable(5,handle);handle.ptr+=step*3;
   cmd->SetComputeRootDescriptorTable(6,handle);handle.ptr+=step*(dlss?2:3);
   cmd->SetComputeRootDescriptorTable(7,handle);
  };
  bind();
  cmd->SetPipelineState(light.Get());cmd->Dispatch((w+7)/8,(h+7)/8,1);sync();
  cmd->SetPipelineState(resolve.Get());cmd->Dispatch((w+7)/8,(h+7)/8,1);
  D3D12_RESOURCE_BARRIER readyForResolve[3]={};
  for(int i=0;i<3;i++)readyForResolve[i].Transition={tex[i].Get(),D3D12_RESOURCE_BARRIER_ALL_SUBRESOURCES,UAV,READ};
  cmd->ResourceBarrier(3,readyForResolve);
  if(dlss){
   NVSDK_NGX_D3D12_DLSS_Eval_Params ev={};
   ev.Feature.pInColor=tex[0].Get();ev.Feature.pInOutput=tex[5].Get();
   ev.pInDepth=tex[1].Get();ev.pInMotionVectors=tex[2].Get();
   float* f=(float*)shared;ev.InJitterOffsetX=-f[20];ev.InJitterOffsetY=-f[21];ev.InReset=data[5]!=0;
   ev.InRenderSubrectDimensions={w,h};ev.InMVScaleX=ev.InMVScaleY=1;
   ev.InPreExposure=ev.InExposureScale=1;ev.InFrameTimeDeltaInMsec=f[22];
   auto result=NGX_D3D12_EVALUATE_DLSS_EXT(cmd.Get(),dlss,params,&ev);
   if(!evals||data[4]==0||!NVSDK_NGX_SUCCEED(result))logline(string(w==ow?"NGX Evaluate DLAA=":"NGX Evaluate DLSS Quality=")+hexcode(result));
   if(!NVSDK_NGX_SUCCEED(result)){submit();throw FeatureError("DLSS evaluation failed");}
   evals++;barrier(tex[5],UAV,READ);bind();
  }
  cmd->SetPipelineState(present.Get());cmd->Dispatch((ow+7)/8,(oh+7)/8,1);
  // Return the working set to its initial state together.
  D3D12_RESOURCE_BARRIER finish[6]={};
  UINT n=0;
  auto move=[&](Buffer& b,D3D12_RESOURCE_STATES from,D3D12_RESOURCE_STATES to){
   finish[n++].Transition={b.Get(),D3D12_RESOURCE_BARRIER_ALL_SUBRESOURCES,from,to};
  };
  move(input,shaderRead,D3D12_RESOURCE_STATE_COPY_DEST);
  if(dlss)move(tex[5],READ,UAV);
  for(int i=0;i<3;i++)move(tex[i],READ,UAV);
  move(output,UAV,D3D12_RESOURCE_STATE_COPY_SOURCE);
  cmd->ResourceBarrier(n,finish);
  if(direct)surface.copy(cmd.Get(),output.Get(),pitch);
  else cmd->CopyResource(readback.Get(),output.Get());
  barrier(output,D3D12_RESOURCE_STATE_COPY_SOURCE,UAV);
  submit(direct);
  if(test&&header[256])verifyCopy(shared+bank,bytes);
  // Frame zero retires before JS regains the header at offset zero. Later
  // GPU copies use a private header and alternate banks. retire() above
  // guarantees the opposite bank is free when this reply reaches JS.
  if(sharedInput){bank=bank==SHARED?HEADER:SHARED;header[1023]=bank;}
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
  if(dlss)NVSDK_NGX_D3D12_ReleaseFeature(dlss);
  if(params)NVSDK_NGX_D3D12_DestroyParameters(params);
  if(ngx)NVSDK_NGX_D3D12_Shutdown1(dev.Get());
  if(eventHandle)CloseHandle(eventHandle);
 }
};
