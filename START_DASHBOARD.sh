#!/bin/bash

# Trading Agents Dashboard Startup Script
# This script starts the web dashboard with proper environment setup

cd "$(dirname "$0")"

echo "======================================================================"
echo "🚀 Starting Trading Agents Dashboard"
echo "======================================================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please create a .env file with your API keys."
    echo ""
    echo "Required variables:"
    echo "  - LLM_PROVIDER (google/openai/anthropic/deepseek)"
    echo "  - GOOGLE_GENAI_API_KEY or DEEPSEEK_API_KEY"
    echo "  - FMP_API_KEY (for financial data)"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Check if required packages are installed
echo "📦 Checking dependencies..."
python -c "import fastapi, uvicorn, websockets" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing web dependencies..."
    pip install fastapi uvicorn websockets -q
fi

echo "✅ Dependencies OK"
echo ""

# Start the server
echo "======================================================================"
echo "🌐 Dashboard will be available at: http://localhost:8000"
echo "======================================================================"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python web_app.py


