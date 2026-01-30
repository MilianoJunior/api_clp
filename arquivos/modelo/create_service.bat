@echo off
cd /d "%~dp0"
CLPReaderService.exe install
CLPReaderService.exe start
pause