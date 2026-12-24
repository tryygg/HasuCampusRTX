@echo off
cd /d "%~dp0data"
"..\runtime\python.exe" -I -B campus.py
if errorlevel 1 pause
