@echo off
setlocal
echo Sayumi JP-Extra Editor - http://127.0.0.1:17800/
wsl.exe --distribution Ubuntu --cd "%~dp0." --exec bash ./workbench/start.sh %*
if errorlevel 1 pause
