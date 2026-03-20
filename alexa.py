import speech_recognition as sr
import pyaudio
import pyttsx3
import webbrowser
import datetime
import wikipedia

recorder = sr.Recognizer()
engine = pyttsx3.init()

# run the test speech
engine.say('Testing voice')
engine.runAndWait()

# voice
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(text):
    print("Alexa:", text)
    engine.say(text)              
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print('Listening...')
            recorder.adjust_for_ambient_noise(source)
            audio = recorder.listen(source)

        text = recorder.recognize_google(audio)
        text = text.lower()
        print("You said:", text)

        if 'alexa' in text:
            command = text.replace('alexa', '').strip()
            return command

    except sr.UnknownValueError:
        print("Didn't catch that")
    except sr.RequestError:
        print("Network error")

    return ""

def run_alexa():
    command = listen()

    if not command:
        return   #prevents silent failure

    print("Command:", command)

    if 'play' in command:
        speak('playing music')
        webbrowser.open("https://spotify.com")

    elif 'time' in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")

    elif 'who is' in command or 'what is' in command:
        try:
            topic = command.replace('who is', '').replace('what is', '').strip()
            info = wikipedia.summary(topic, sentences=2)
            speak(info)
        except:
            speak("Sorry, I couldn't find information")

    elif 'open youtube' in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif 'open google' in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "what's my name" in command or "what is my name" in command:
        speak("I don't know your name yet")

    elif 'stop' in command:
        speak("Goodbye!")
        exit()

    else:
        speak("I didn't understand that command")

# run continuously
while True:
    run_alexa()