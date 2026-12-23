from flask import Flask, render_template, request, jsonify
from faster_whisper import WhisperModel
from piper import PiperVoice

import requests
import tempfile
import os
import io
import wave
import time


app = Flask(__name__)

print("Loading models...")

model = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=4)
voice = PiperVoice.load("voices/en_US-lessac-medium.onnx")

print("Voice assistant ready!")

histories = {}                                               # NEW


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/transcribe", methods=["POST"])
def transcribe():

    audio = request.files.get("audio")

    if not audio:
        return jsonify({"error": "No audio received"}), 400

    temp_file = None

    try:
        with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as file:
            audio.save(file)
            temp_file = file.name

        start = time.time()

        segments, _ = model.transcribe(temp_file)

        text = ""

        for segment in segments:
            text += segment.text

        print("You:", text)
        print("Whisper time:", round(time.time() - start, 2))

        return jsonify({"transcript": text.strip()})

    except Exception as error:
        print("Whisper error:", error)
        return jsonify({"error": str(error)}), 500

    finally:
        if temp_file and os.path.exists(temp_file):
            os.remove(temp_file)


@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()
    message = data.get("message", "")
    history = histories.setdefault(data.get("session_id", "default"), [])   # NEW

    prompt = (
        "You are a friendly voice assistant. "
        "Talk naturally and use simple English. "
        "Keep replies short unless more details are needed. "
        "Be helpful, honest and supportive. "
        "Explain things clearly when teaching.\n\n"
        + "".join(history[-10:]) +                           # NEW
        "User: " + message + "\n"
        "Assistant:"
    )

    try:
        start = time.time()

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:3b",
                "prompt": prompt,
                "stream": False,
                "options": {"num_predict": 180, "stop": ["\nUser:"]}   # CHANGED
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        reply = result["response"].strip()                   # NEW
        history.append(f"User: {message}\nAssistant: {reply}\n")   # NEW

        print("Qwen time:", round(time.time() - start, 2))

        return jsonify({"reply": reply})                     # CHANGED

    except requests.RequestException as error:
        print("Qwen error:", error)
        return jsonify({"error": "Could not connect to Qwen."}), 500


@app.route("/speak", methods=["POST"])
def speak():

    data = request.get_json()
    text = data.get("text", "")

    try:
        start = time.time()

        audio = io.BytesIO()

        with wave.open(audio, "wb") as wav_file:
            voice.synthesize_wav(text, wav_file)

        print("Piper time:", round(time.time() - start, 2))

        return audio.getvalue(), 200, {
            "Content-Type": "audio/wav"
        }

    except Exception as error:
        print("Piper error:", error)
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)