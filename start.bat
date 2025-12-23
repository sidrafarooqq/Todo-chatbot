@echo off
start powershell -NoExit -Command ".\start_backend.ps1"
start powershell -NoExit -Command ".\start_frontend.ps1"
echo Processes started in separate windows.
