from tkinter import *
import speech_recugnition as sr

root=Tk()
root.geometry("500x500")

def r_audio():
    speech_recognizer=sr.Recognizer()
    with sr.Microphone as source:
        audio=speech_reconizer.listen(source)
        voice_data=''
        try:
            voice_data=speech_recognizer.recognize_google(audio,language='en-in')
        except sr.UnknownValueError:
            print('Please do not repeat this')
    print(voice_data)
r_audio()
root.mainloop()