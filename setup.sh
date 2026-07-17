#!/bin/bash

# AI Manga Video Generator - Setup Script

set -e

echo "═══════════════════════════════════════════════════"
echo "🎬 AI Manga Video Generator - Setup"
echo "═══════════════════════════════════════════════════"
echo ""

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION found"
echo ""

echo "📦 Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

echo "⬆️  Upgrading pip..."
pip install --upgrade pip setuptools wheel
echo "✓ pip upgraded"
echo ""

echo "📥 Installing Python dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

echo "📁 Creating directories..."
mkdir -p output cache logs models docs src config
echo "✓ Directories created"
echo ""

echo "════════════════════════════════════════════════"
echo "✅ Setup Complete!"
echo "════════════════════════════════════════════════"
echo ""
echo "📖 Next steps:"
echo "1. Read: docs/INSTALLATION.md"
echo "2. Install: Ollama (LLM) and Stable Diffusion WebUI"
echo "3. Run: python main.py --prompt \"your prompt here\""
echo ""
