@echo off
setlocal
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
if errorlevel 1 exit /b 1
cl /nologo /EHsc /std:c++17 /O2 /DUNICODE /D_UNICODE /utf-8 /Fo:"%~1\capture-rate.obj" /Fe:"%~1\capture-rate.exe" "%~dp0capture-rate.cpp" windowsapp.lib d3d11.lib user32.lib
exit /b %errorlevel%
