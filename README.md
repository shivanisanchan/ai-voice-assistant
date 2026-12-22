# AI Voice Assistant

A locally running AI voice assistant built using Python, Flask, JavaScript, Faster-Whisper, Qwen and Piper.

The assistant records voice input through a web interface, converts speech into text, generates a response using a local language model and converts the response back into speech.

## Features

- Voice recording through a browser
- Speech-to-text conversion using Faster-Whisper
- AI-generated responses using Qwen 2.5
- Text-to-speech conversion using Piper
- Conversation history for contextual responses
- Simple web interface with recording controls
- Processing status updates
- Execution time tracking for each AI component
- Local AI processing using Ollama

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Backend logic and AI integration |
| Flask | Communication between frontend and backend |
| HTML | Web page structure |
| CSS | Web page styling |
| JavaScript | Audio recording and API communication |
| Faster-Whisper | Speech-to-text conversion |
| Qwen 2.5 (3B) | AI response generation |
| Ollama | Running the language model locally |
| Piper | Text-to-speech conversion |

## System Architecture

```text
User speaks
    |
    v
Browser (JavaScript)
    |
    v
Flask Backend
    |
    v
Faster-Whisper (Speech to Text)
    |
    v
Qwen 2.5 via Ollama (AI Response)
    |
    v
Piper (Text to Speech)
    |
    v
Browser Audio Playback
```

## How It Works

1. The user clicks the Start Recording button.
2. JavaScript accesses the microphone using the browser's MediaRecorder API.
3. The user clicks Stop Recording.
4. The recorded audio is sent to the Flask backend.
5. Faster-Whisper converts the audio into text.
6. The text is sent to Qwen through the Ollama API.
7. Qwen generates a response using the current message and conversation history.
8. Piper converts the generated response into WAV audio.
9. The browser plays the audio response.

## Project Structure

```text
AI_Voice_Assistant/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- static/
|   |-- script.js
|   |-- style.css
|
|-- templates/
|   |-- index.html
|
|-- en_US-lessac-medium.onnx
|-- en_US-lessac-medium.onnx.json
```

The Piper voice model files need to be downloaded separately.

## Backend API Endpoints

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Loads the web interface |
| `/transcribe` | POST | Converts recorded audio into text |
| `/ask` | POST | Generates an AI response |
| `/speak` | POST | Converts the response into speech |

## AI Models

### Faster-Whisper

- Model: base.en
- Device: CPU
- Compute type: int8
- CPU threads: 4
- Used for English speech recognition

### Qwen 2.5

- Model: qwen2.5:3b
- Runs locally through Ollama
- Generates conversational responses
- Uses previous conversation messages as context

### Piper

- Voice model: en_US-lessac-medium
- Converts text into WAV audio
- Runs locally on the CPU

## Conversation History

The assistant stores previous user messages and AI responses in memory.

The recent conversation history is included in the prompt sent to Qwen, allowing the assistant to respond with context.

History is stored temporarily while the backend is running and is cleared when the application restarts.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shivanisanchan/ai-voice-assistant.git
cd ai-voice-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Install Ollama from https://ollama.com/

Download the language model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before starting the application.

### 5. Download the Piper voice model

Download the Lessac medium English voice model and its configuration file.

Place both files in the project root directory:

- `en_US-lessac-medium.onnx`
- `en_US-lessac-medium.onnx.json`

### 6. Run the application

```bash
python app.py
```

Open the following address in your browser:

http://localhost:5000

Allow microphone access when prompted.

## Performance

The following are approximate processing times measured during local testing.

| Component | Processing Time |
| --- | --- |
| Faster-Whisper | 1.25 seconds |
| Qwen 2.5 | 5.97 seconds |
| Piper | 0.92 seconds |

Total model processing time: approximately 8.14 seconds.

Actual processing time may vary depending on the hardware, input audio length and generated response.

## Hardware and Software

- Operating System: Windows 11
- RAM: 16 GB
- Processing: CPU
- Development Environment: VS Code
- Backend: Python and Flask
- Frontend: HTML, CSS and JavaScript

## Challenges and Learning

Some of the challenges faced during development were:

- Connecting the browser interface to the Python backend
- Handling recorded audio files
- Running multiple AI models on a CPU
- Managing response generation time
- Maintaining conversation context
- Converting generated speech into playable audio

This project helped me understand how different AI models can be connected through APIs to build a complete voice-based application.

## Future Improvements

- Reduce response generation time
- Add automatic silence detection
- Improve conversation history management
- Support multiple languages
- Add continuous voice interaction
- Improve the user interface

## Author

Shivani S Anchan
