@echo off
REM 🚀 TELEGRAM AUTO SENDER - SETUP SCRIPT (Windows)
REM Automatic setup for Windows

cls

echo.
echo ╔═══════════════════════════════════════════════════════════════╗
echo ║                                                               ║
echo ║     🚀 TELEGRAM AUTO SENDER - SETUP 🚀                       ║
echo ║                                                               ║
echo ║     Welcome! Let's set up your bot in minutes!               ║
echo ║                                                               ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed!
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found
echo.

REM Check pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip is not installed!
    echo Please reinstall Python with pip
    pause
    exit /b 1
)

echo ✅ pip found
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

if %errorlevel% neq 0 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment created
echo.

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

if %errorlevel% neq 0 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment activated
echo.

REM Install requirements
echo 📥 Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Failed to install requirements
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

REM Create .env file
if not exist .env (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo ✅ .env file created
    echo.
    echo ⚠️  IMPORTANT: Edit .env and add your credentials:
    echo    BOT_TOKEN - from @BotFather
    echo    API_ID - from my.telegram.org
    echo    API_HASH - from my.telegram.org
    echo.
) else (
    echo ✅ .env file already exists
    echo.
)

REM Create directories
if not exist bot_data mkdir bot_data
if not exist bot_logs mkdir bot_logs

echo ✅ Directories created
echo.

REM Summary
cls
echo.
echo ╔═══════════════════════════════════════════════════════════════╗
echo ║                   ✅ SETUP COMPLETE!                         ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.

echo 📋 NEXT STEPS:
echo.
echo 1. Edit your .env file with credentials:
echo    - Open .env in any text editor
echo    - Add your BOT_TOKEN, API_ID, API_HASH
echo    - Save the file
echo.
echo 2. In Command Prompt 1, run:
echo    venv\Scripts\activate.bat
echo    python telegram_bot_manager_v2.py
echo.
echo 3. In Command Prompt 2, run:
echo    venv\Scripts\activate.bat
echo    python web_dashboard.py
echo.
echo 4. Open Telegram and find your bot
echo    Send /start
echo.
echo 5. Open http://localhost:5000 in your browser
echo.
echo ═══════════════════════════════════════════════════════════════
echo.
echo Need help? Read: docs\START_HERE.py
echo.
echo 🚀 Your bot will be live in minutes!
echo.
pause
