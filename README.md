# AI Voice Assistant

This is a voice assistant I built using Python, Flask and JavaScript. It takes user's questions as voice input from the browser and replies back in voice.

## Features

- I have used the browser microphone to record the user's voice.
- I have used Faster Whisper model to convert the user's speech into text format
- I have used Qwen model to generate answers through the Ollama software.
- I have used Piper model to convert the assistant's answers back into speech.
- I have designed a simple web page using HTML and CSS that allows the user to interact with the AI Voice Assistant.

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Backend  |
| Flask | Used to connect the Web page to the Backend |
| HTML and CSS | Used to structure and style the webpage |
| JavaScript | Acts as a middleman between the browser and Flask Backend |
| Faster Whisper | Used to convert speech into text |
| Qwen | Used to generate answers |
| Ollama | Software tool used to run Qwen model locally |
| Piper | Used to convert text into speech |

## How It Works

Through the web interface, the user clicks Start Recording and speaks or asks questions through the microphone. When the user clicks Stop Recording, the audio which is recorded is sent to Flask.

In the backend, The Faster Whisper model converts that audio into text. This text is sent to Qwen model through Ollama to generate an answer. Finally after the answer is generated, Piper model is used to convert the answer into speech and that audio is played in the browser.


## AI Models

I have used the Faster Whisper base.en model for English speech recognition.

I have used Qwen 2.5 3B model to generate answers for the user's queries through Ollama Software.

I have used the Piper TTS model to convert text into speech.

## Installation and Setup

1. Clone the repository and open the project folder.
2. Create a Python virtual environment and activate it.
3. Install the required packages using the command `pip install -r requirements.txt`.
4. Install Ollama and download the model using `ollama pull qwen2.5:3b`.
5. Download the Piper voice model and its configuration files and then place them in the required project folder.
6. Run the project using the command `python app.py`.
7. Open `http://localhost:5000` and allow the browser's microphone access.

## Challenges and Learning

Initially, I found it difficult working with AI models and building familiarity. and managing the requests between frontend and backend was quite challenging. I also faced issues with the time taken to generate answers. But through this project, I learned how to connect different AI models and how API can be used for communication between Frontend and Backend.

## Future Improvements

I would like to reduce the processing and the overall response time, add automatic recording, handle interruptions and support multilingual communication. I would also like to improve the web page design to make it even more interactive and polished.

## Author

Shivani S Anchan
