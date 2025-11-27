cat > setup.sh <<'EOF'
#!/usr/bin/env bash
# setup.sh – One-click installer for Market Assistant
# Works on Linux, macOS, Raspberry Pi, WSL, GitHub Codespaces
# Created by @adilabdev – November 27, 2025

set -e  # Stop on any error

echo "=================================================="
echo "   Market Assistant – Installing dependencies"
echo "=================================================="

# 1. Create and activate virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv 2>/dev/null || python -m venv .venv
source .venv/bin/activate

# 2. Upgrade pip and install required packages
echo "Installing Python packages (openai-whisper, gtts, pyaudio)..."
pip install --upgrade pip > /dev/null
pip install openai-whisper gtts pyaudio > /dev/null

# 3. Create temp folder
mkdir -p temp

# 4. Pre-download Whisper model (only once)
echo "Downloading Whisper 'base' model (~300 MB, one-time only)..."
python -c "import whisper, sys; print('Downloading model...'); whisper.load_model('base'); print('Model ready!')"

echo ""
echo "SETUP COMPLETE!"
echo ""
echo "To run the assistant:"
echo "   source .venv/bin/activate"
echo "   python main.py"
echo ""
echo "For fully offline mode on Raspberry Pi:"
echo "   - Edit main.py → USE_GTTS = False"
echo "   - Run: sudo apt install espeak-ng -y"
echo ""
echo "Enjoy your voice-powered market assistant!"
echo "=================================================="
EOF

# Make it executable
chmod +x setup.sh