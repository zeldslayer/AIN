@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  echo Primero crear el entorno e instalar requirements.txt segun README.md.
  exit /b 1
)
.venv\Scripts\python.exe -m ain %*
