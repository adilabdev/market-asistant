# market-asistant

Markdown# Market Assistant – Voice-Powered Shopping Guide for the Visually Impaired  
**A fully offline-capable, Turkish-speaking smart market assistant**

Just speak into the microphone:  
“Zeytinyağı fiyatı ne?”, “Bulgur var mı?”, “Pastırma kaç lira?”  
The assistant instantly answers with a natural female voice!

### Features
- 100% Turkish speech recognition (OpenAI Whisper – works offline after first download)
- Natural female voice output (Google TTS for testing · espeak-ng on Raspberry Pi)
- Works with real supermarket data (`products.json`)
- Keyboard fallback for environments without a mic (GitHub Codespaces)
- Fully offline on Raspberry Pi
- Single-file, zero-config core

### Quick Start (Choose your environment)

#### 1. Local Computer (Windows / macOS / Linux) – Real microphone works!
```bash
git clone https://github.com/adilabdev/market-asistant.git
cd market-asistant
python -m venv .venv

# Windows
.\.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install --upgrade pip
pip install openai-whisper gtts pyaudio

python main.py
If PyAudio fails on Windows:
Bashpip install pipwin
pipwin install pyaudio
2. GitHub Codespaces (no microphone → keyboard input)
Bashpython -m venv .venv
source .venv/bin/activate
pip install openai-whisper gtts pyaudio
python main.py
→ The assistant will ask you to type instead of listening.
3. Raspberry Pi – 100% Offline Mode
Bashgit clone https://github.com/adilabdev/market-asistant.git
cd market-asistant
python3 -m venv .venv
source .venv/bin/activate
pip install openai-whisper pyaudio

# Edit main.py → change line to:
# USE_GTTS = False

sudo apt update && sudo apt install -y espeak-ng
python main.py
Try these phrases

“zeytinyağı”
“pastırma fiyatı”
“bulgur pirinç”
“tereyağı var mı”
“bebek maması”
“dondurma gazoz”

Files

main.py → main program
products.json → your real supermarket database
keywords_tr.json → Turkish keyword mapping
temp/ → temporary audio files (auto-created)

Credits
Built with love for visually impaired shoppers who deserve independence.


### One-Click Setup (Linux/macOS/Raspberry Pi/WSL/Codespaces)
```bash
bash setup.sh
python main.py



Made with ❤️ by @adilabdev – November 27, 2025
textJust run this in your project folder to create the English version:

```bash
cat > README.md <<'EOF'
# (paste the entire English README above here)
EOF
