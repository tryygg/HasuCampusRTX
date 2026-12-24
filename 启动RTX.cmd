@echo off
setlocal
set "HASU_CAMPUS_ROOT=%~dp0HasuCampus"
if not exist "%HASU_CAMPUS_ROOT%\data\resources.json" goto missing
if not exist "%~dp0RTX\bin\HasuCampusRTX.exe" goto missing
start "" /D "%~dp0RTX\bin" "%~dp0RTX\bin\HasuCampusRTX.exe"
exit /b %errorlevel%
:missing
echo Missing campus data or RTX executable. Please check the complete project folder.
pause
exit /b 1
