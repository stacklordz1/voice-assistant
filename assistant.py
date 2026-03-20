import speech_recognition as sr
import pyaudio
import pywhatkit
from gtts import gTTS
# from playsound import playsound

def speech(text):
    print(text)
    lang = 'en'
    output = gTTS(text=text, lang=lang, slow=False)
    
    output.save('./sounds/output.mp3') 
    # playsound('./sounds/output.mp3')




def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Say Something....')
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
        text = r.recognize_google(audio)
        print(f'You said: {text}')
        
text = get_audio()
if 'youtube' in text.lower():
    speech('Opening Youtube For you!!')   
    pywhatkit.playonyt(text)
else:
    speech('Opening Google For you!!')   
    pywhatkit.search(text)
    