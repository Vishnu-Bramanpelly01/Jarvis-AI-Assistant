import speech_recognition as sr
import subprocess
import webbrowser
import music

recognizer = sr.Recognizer()
def process(command):
    if "youtube" in command.lower():
        return webbrowser.open("https://www.youtube.com")
    elif "google" in command.lower():
            return webbrowser.open("https://www.google.com")
    elif "facebook" in command.lower():
        return webbrowser.open("https://www.facebook.com")
    elif "play" in command.lower():

        song=command.lower().split(" ")[1]
        link=music.music[song]
        webbrowser.open(link)
   



def speak(text):
    command = f"""
    Add-Type -AssemblyName System.Speech
    $speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $speaker.Volume = 100
    $speaker.Speak('{text}')
    $speaker.Dispose()
    """

    subprocess.run(["powershell", "-NoProfile", "-Command", command])

if __name__ == "__main__":

    speak("Intializing Jarvis.... ")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(
                    source,
                    timeout=2,
                    phrase_time_limit=2
                )

            command = recognizer.recognize_google(audio)
           

            if "jarvis" in command.lower():
              
               speak("Hello sir how can i help you. ")
               with sr.Microphone() as source:
                    print("waiting...")
                    audio = recognizer.listen(
                                   source,
                                   timeout=5,
                                   phrase_time_limit=3
                               )
               
                    command = recognizer.recognize_google(audio)
                    process(command)
                           
                

        except Exception as e:
            print("Error:", e)
