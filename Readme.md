🗣️ Voice-Controlled Virtual Assistant (Alexa Clone)

A simple voice-controlled virtual assistant built with Python that can:

Listen to your voice commands

Respond with speech

Open websites like YouTube and Google

Tell the current time

Fetch quick summaries from Wikipedia

This project is ideal for learning Python speech recognition, text-to-speech, and basic AI assistants.

🔹 Features

Wake-word detection (“Alexa”)

Play music (opens Spotify)

Tell current time

Open websites (YouTube, Google)

Fetch Wikipedia summaries

Continuous listening loop

Graceful handling of unknown commands

💻 Installation
1. Clone the repository
git clone https://github.com/yourusername/voice-assistant.git
cd voice-assistant
2. Install dependencies

Make sure you have Python 3.7+ installed.

Install required packages using pip:

pip install SpeechRecognition pyttsx3 pyaudio wikipedia

⚠️ Note for Windows users:
If you get an error installing pyaudio, use:

pip install pipwin
pipwin install pyaudio
⚙️ Setup

Open the main Python script (alexa.py) in your editor.

Make sure your microphone is connected and working.

Run the program:

python main.py

Speak commands with “Alexa” first, e.g.:

“Alexa, what time is it?”

“Alexa, open YouTube”

“Alexa, who is Elon Musk?”

To stop the assistant, say:

“Alexa, stop”

🔹 Notes

The assistant uses Google Speech Recognition, so you need an active internet connection for speech-to-text.

pyttsx3 is used for text-to-speech; make sure your system volume is on.

Wikipedia summaries are limited to 2 sentences to keep responses concise.

How to use it

Once you have the file in your project folder, you (or anyone) can install all dependencies with one command:

pip install -r requirements.txt

This ensures everyone has the same versions and your assistant runs without errors.

💡 Next Improvements

Add memory to remember your name

Open local apps or play local music

Connect to AI APIs for smarter responses

Add GUI for a desktop application

📌 Author

Festus – upcoming web developer & Python enthusiast