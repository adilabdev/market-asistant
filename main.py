# main.py – OPENAI WHISPER VERSİYONU (27 Nov 2025 – 403 Hatası Yok, Offline)
# English comments, Turkish speech
# Works perfectly in venv, Codespaces, Raspberry Pi

import os
import json
import time
import whisper          # openai-whisper (stable, no 403 errors)
from gtts import gTTS
import pyaudio
import wave

# ==================== CONFIG ====================
USE_GTTS = True                     # True for Codespaces (internet for TTS)
                                    # False for Raspberry Pi (offline espeak)
PRODUCTS_FILE   = "products.json"
KEYWORDS_FILE   = "keywords_tr.json"
MAX_PRODUCTS    = 3
# ================================================

print("Loading Whisper 'base' model (first run ~30 sec, offline after)...")
model = whisper.load_model("base")  # "base" = accurate for Turkish, no HF token needed

# ----------------- TTS (Google TTS for testing) -----------------
def speak(text: str):
    if USE_GTTS:
        tts = gTTS(text=text, lang='tr', slow=False)
        path = "temp/out.mp3"
        tts.save(path)
        print(f"\nSPEECH: {text}")
        print("   → Double-click temp/out.mp3 in VS Code to hear!\n")
    else:
        os.system(f'espeak-ng -v tr "{text}"')  # Offline on Pi

# ----------------- Load data -----------------
with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)
with open(KEYWORDS_FILE, "r", encoding="utf-8") as f:
    keywords = json.load(f)

last_answer = ""

# ----------------- Speech → Text -----------------
def listen_and_transcribe(sec: int = 7) -> str:
    p = pyaudio.PyAudio()
    FORMAT = pyaudio.paInt16
    stream = p.open(format=FORMAT, channels=1, rate=16000,
                    input=True, frames_per_buffer=1024)
    print("Listening...")
    frames = []
    for _ in range(0, int(16000 / 1024 * sec)):
        frames.append(stream.read(1024, exception_on_overflow=False))
    stream.stop_stream(); stream.close(); p.terminate()

    wf = wave.open("temp/ses.wav", "wb")
    wf.setnchannels(1); wf.setsampwidth(p.get_sample_size(FORMAT)); wf.setframerate(16000)
    wf.writeframes(b''.join(frames)); wf.close()

    result = model.transcribe("temp/ses.wav", language="tr")  # Turkish focus
    text = result["text"].strip().lower()
    return text

# ----------------- Product logic -----------------
def find_products(text: str):
    found = []
    for name, words in keywords.items():
        if any(w in text for w in words):
            if name not in found:
                found.append(name)
    return found[:MAX_PRODUCTS]

def build_answer(name: str) -> str:
    global last_answer
    items = [p for p in products if p["product_name"] == name]
    if not items:
        return f"Maalesef {name} reyonumuzda yok."
    s = f"{name.capitalize()} çeşitleri: "
    for p in items:
        s += f"{p['brand']} {int(p['quantity_value'])} {p['quantity_unit']} {p['price']:.2f} lira, "
    last_answer = s[:-2] + "."
    return last_answer

# ==================== START ====================
os.system("mkdir -p temp")
speak("Market asistanına hoş geldiniz. Size nasıl yardımcı olabilirim?")

while True:
    try:
        user = listen_and_transcribe(8)
        print(f"User: {user}")

        if len(user) < 3:
            speak("Üzgünüm, anlayamadım. Tekrar söyler misiniz?")
            continue
        if any(w in user for w in ["tekrar","evet","bir daha"]):
            if last_answer:
                speak(last_answer)
            continue

        found = find_products(user)
        if not found:
            speak("Anlayamadım. Bulgur, pirinç, zeytinyağı, pastırma gibi bir şey mi arıyorsunuz?")
            continue
        elif len(found) == 1:
            speak(build_answer(found[0]) + " Tekrar dinlemek ister misiniz?")
        else:
            speak(f"{', '.join(found[:-1])} ve {found[-1]} mı dediniz? Hepsini söyleyeyim mi?")
            reply = listen_and_transcribe(6)
            if any(w in reply for w in ["evet","hepsi","tamam"]):
                for p in found:
                    speak(build_answer(p))
                speak("Başka bir şey var mı?")
            else:
                speak(build_answer(found[0]))

    except KeyboardInterrupt:
        speak("Görüşmek üzere!")
        break