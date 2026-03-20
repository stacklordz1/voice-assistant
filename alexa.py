import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import wikipedia

# Initialize recognizer and TTS engine
recorder = sr.Recognizer()
engine = pyttsx3.init()

# Voice setup
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# Test voice
engine.say("Testing voice")
engine.runAndWait()

# Speak function
def speak(text):
    print("Alexa:", text)
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recorder.adjust_for_ambient_noise(source)
            audio = recorder.listen(source)
        text = recorder.recognize_google(audio)
        text = text.lower()
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Didn't catch that")
        return ""
    except sr.RequestError:
        print("Network error")
        return ""

# Run Alexa function
def run_alexa():
    text = listen()
    if not text:
        return

    # Check for wake word
    if 'alexa' in text:
        # Remove wake word
        command = text.replace('alexa', '').strip()
    else:
        return  # ignore if wake word not said

    print("Command:", command)

    # Commands
    if 'play' in command:
        speak("Playing music")
        webbrowser.open("https://spotify.com")

    elif 'time' in command:
        time_now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time_now}")

    elif 'who is' in command or 'what is' in command:
        try:
            topic = command.replace('who is', '').replace('what is', '').strip()
            info = wikipedia.summary(topic, sentences=2)
            speak(info)
        except:
            speak("Sorry, I couldn't find information")

    elif "what's my name" in command or "what is my name" in command:
        speak("I don't know your name yet")

    elif 'open youtube' in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif 'open google' in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif 'stop' in command:
        speak("Goodbye!")
        exit()

    else:
        speak("I didn't understand that command")

# Run continuously
while True:
    run_alexa()