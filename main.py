import speech_recognition as sr
import webbrowser
import pyttsx3


recognizer=sr.Recognizer()
main_engine=pyttsx3.init()

def speak(text):
    main_engine.say(text)
    main_engine.runAndWait()


if (__name__=="__main__"):
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source)
            
           
        try:

           
            command=r.recognize_sphinx(audio)

            print(command)   

        except sr.UnKnownValueError:
            print("Sphinx could not understand the audio")
        except sr.RequestError as e:
            print("Sphinx error;{0}",format(e))
            