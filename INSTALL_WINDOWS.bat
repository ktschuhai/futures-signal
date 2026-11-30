@echo off
cd /d "%~dp0"
where py >nul 2>nul || (echo Python launcher not found. Install Python 3.10-3.12 and tick Add to PATH.& pause & exit /b 1)
py -3 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Base dependencies installed. Now install DNSE Market Data SDK using its official README.
pause
