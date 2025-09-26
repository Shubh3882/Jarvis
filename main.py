import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import google.generativeai as genai
import re

genai.configure(api_key="AIzaSyB-zFjmEgD1V1oHgrw0kZYXi8GKr4ngTHU")
recognizer = sr.Recognizer()
engine = pyttsx3.init()
news_api = "6285b7abcea048699de98e7cb174e3cf"
def speak(text):
    cleaned_text = re.sub(r"[*_|~`]", "", text)  
    engine.say(cleaned_text)
    engine.runAndWait()

def aiProcess(command):
        model = genai.GenerativeModel("gemini-1.5-pro")
        response = model.generate_content(command)
        return response.text

def processCommand(c):
    # open browser
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    # open songs
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={news_api}")
        if r.status_code == 200:
            data =r.json()
            articles = data.get("articles",[])
            for article in articles:
                speak(article["title"])
        else:
            print("Error")
    else:
        # let gemini handle the request
        output = aiProcess(c)
        speak(output)
        
if __name__ == "__main__" :
    speak ("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"      
        # obtain audio from the microphone
        r = sr.Recognizer()
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source,timeout=5,phrase_time_limit=10)
            word=r.recognize_google(audio)
            if(word.lower()=="jarvis"):
                speak("Ya")
                #  Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command=r.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))





    