#!/bin/bash

echo "=================================="
echo "   SmartEd Dashboard Launcher"
echo "=================================="

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Kill any existing Streamlit instances
echo ""
echo "[1/5] Stopping existing instances..."
pkill -f "streamlit" 2>/dev/null
sleep 1
echo "     ✓ Done"

# Start Ollama AI service
echo ""
echo "[2/5] Starting Ollama AI service..."
if command -v ollama &> /dev/null; then
    if ! pgrep -f "ollama serve" > /dev/null; then
        nohup ollama serve > /dev/null 2>&1 &
        sleep 3
        echo "     ✓ Ollama service started"
    else
        echo "     ✓ Ollama already running"
    fi
else
    echo "     ⚠ Ollama not installed - AI features offline"
fi

# Activate virtual environment
echo ""
echo "[3/5] Activating Python environment..."
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "     ✓ Virtual environment activated"
else
    echo "     ⚠ No venv found, using system Python"
fi

# Start ngrok in background
echo ""
echo "[4/5] Starting ngrok..."
if command -v ngrok &> /dev/null; then
    # Kill any existing ngrok sessions
    pkill -f "ngrok" 2>/dev/null
    sleep 1

    # Start ngrok in background
    nohup ngrok http 8502 --log=stdout > ngrok.log 2>&1 &
    sleep 5  # wait for ngrok to initialize

    # Fetch the public URL from ngrok log
    NGROK_URL=$(grep -o 'https://[a-z0-9.-]*\.ngrok-free\.dev' ngrok.log | head -n 1)
    if [ -n "$NGROK_URL" ]; then
        echo "     ✓ ngrok running: $NGROK_URL"
    else
        echo "     ⚠ Failed to get ngrok URL. Check ngrok manually."
    fi
else
    echo "     ⚠ ngrok not installed - public link unavailable"
fi

# Start Streamlit dashboard
echo ""
echo "[5/5] Starting SmartEd Dashboard..."
echo "=================================="
echo "     Local URL: http://localhost:8502"
[ -n "$NGROK_URL" ] && echo "     Public URL: $NGROK_URL"
echo "=================================="
echo ""

streamlit run ui/app.py --server.port 8502 --server.headless true
