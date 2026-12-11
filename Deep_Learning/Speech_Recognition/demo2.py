# pyaudio,SpeechRecognition
import speech_recognition as sr
#import pyaudio 

def speech_text():
    r = sr.Recognizer()
    while True:
        with sr.Microphone() as source:
            print("Speak........")
            audio = r.listen(source)
            try:
                text = r.recognize_google(audio)
                if text.lower()=='stop':
                    break
                print("You said : ",text)
            except:
                print("Did not hear anything. Repeat..")
speech_text()