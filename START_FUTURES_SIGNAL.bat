@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (echo Please run INSTALL_WINDOWS.bat first.& pause & exit /b 1)
if not exist .env (echo Missing .env. Copy .env.example to .env and enter Production credentials locally.& pause & exit /b 1)
call .venv\Scripts\activate.bat
start "FUTURES SIGNAL" http://127.0.0.1:8765
python -m uvicorn server:app --host 127.0.0.1 --port 8765
pause
