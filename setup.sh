#!/bin/bash

# 🚀 TELEGRAM AUTO SENDER - SETUP SCRIPT
# Automatic setup for Unix/Linux/Mac

clear

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║     🚀 TELEGRAM AUTO SENDER - SETUP 🚀                       ║"
echo "║                                                               ║"
echo "║     Welcome! Let's set up your bot in minutes!               ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.8+ from https://python.org"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Python $PYTHON_VERSION found"
echo ""

# Check pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip is not installed!"
    echo "Please install pip with: apt install python3-pip"
    exit 1
fi

echo "✅ pip found"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

if [ $? -ne 0 ]; then
    echo "❌ Failed to activate virtual environment"
    exit 1
fi

echo "✅ Virtual environment activated"
echo ""

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install requirements"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Create .env file
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your credentials:"
    echo "   BOT_TOKEN - from @BotFather"
    echo "   API_ID - from my.telegram.org"
    echo "   API_HASH - from my.telegram.org"
    echo ""
else
    echo "✅ .env file already exists"
    echo ""
fi

# Create directories
mkdir -p bot_data bot_logs

echo "✅ Directories created"
echo ""

# Summary
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                   ✅ SETUP COMPLETE!                         ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

echo "📋 NEXT STEPS:"
echo ""
echo "1. Edit your .env file with credentials:"
echo "   nano .env"
echo ""
echo "2. In Terminal 1, run:"
echo "   source venv/bin/activate"
echo "   python telegram_bot_manager_v2.py"
echo ""
echo "3. In Terminal 2, run:"
echo "   source venv/bin/activate"
echo "   python web_dashboard.py"
echo ""
echo "4. Open Telegram and find your bot"
echo "   Send /start"
echo ""
echo "5. Open http://localhost:5000 in browser"
echo ""
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo "Need help? Read: docs/START_HERE.py"
echo ""
echo "🚀 Your bot will be live in minutes!"
echo ""
