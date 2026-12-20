@echo off
setlocal
set PYTHONUTF8=1
pushd "%~dp0"
python run_scholarship.py
if errorlevel 1 pause
popd
