@echo off
cd /d "%~dp0"
if not exist test mkdir test
if not exist bin mkdir bin
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
if errorlevel 1 exit /b 1
set DXC=C:\Program Files (x86)\Windows Kits\10\bin\10.0.22621.0\x64\dxc.exe
"%DXC%" /nologo /T cs_6_5 /E light /O3 /Fo bin\campus.cso src\campus.hlsl
if errorlevel 1 exit /b 1
"%DXC%" /nologo /T cs_6_5 /E resolve /O3 /Fo bin\resolve.cso src\campus.hlsl
if errorlevel 1 exit /b 1
"%DXC%" /nologo /T cs_6_5 /E finish /O3 /Fo bin\present.cso src\campus.hlsl
if errorlevel 1 exit /b 1
"%DXC%" /nologo /T cs_6_5 /E light /D GPU_INPUT=1 /O3 /Fo bin\campus-gpu.cso src\campus.hlsl
if errorlevel 1 exit /b 1
"%DXC%" /nologo /T cs_6_5 /E resolve /D GPU_INPUT=1 /O3 /Fo bin\resolve-gpu.cso src\campus.hlsl
if errorlevel 1 exit /b 1
copy /Y src\bridge.js bin\bridge.js >nul
cl /nologo /std:c++17 /EHsc /O2 /MT /utf-8 /DUNICODE /D_UNICODE /DNOMINMAX /I sdk\wv\build\native\include /I sdk\ngx /Fo:test\ /Fe:bin\HasuCampusRTX.exe src\main.cpp /link /SUBSYSTEM:WINDOWS /INCREMENTAL:NO sdk\wv\build\native\x64\WebView2LoaderStatic.lib sdk\ngx\nvsdk_ngx_s.lib d3d12.lib dxgi.lib dxguid.lib shlwapi.lib user32.lib shell32.lib wintrust.lib ole32.lib oleaut32.lib version.lib advapi32.lib windowscodecs.lib gdi32.lib comctl32.lib crypt32.lib
exit /b %errorlevel%
