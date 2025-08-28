import pyttsx3
import speech_recognition as sr
import time
import wikipedia
import webbrowser
from AppOpener import open
import pandas as pd
import os
from plyer import notification
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)
# file = pd.read_csv("D:\Jarvis Project\data2.csv")
# df = pd.DataFrame(file)
def speak(audio):
    engine.say(audio)
    engine.runAndWait()
# allows the system to give output in form of speech

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        r.pause_threshold = 0.8
        r.energy_threshold = 1000
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"User said {query}\n")

    except sr.RequestError:
        print("Could not connect to Google Speech Recognition service.")
        return None
    except Exception as e:
        print("Error:", e)
        return None
#allows to convert speech input into text

def begin():
    msg = "Hi, what can i do for you"
    engine.say(msg)
    engine.runAndWait()

def aboutAssitant(s):
    if "which apps can you open" in s:
        x = ["google","youtube","vs code", "microsoft excel"]
        speak(f"i can open {x}, but you can always add more apps that i can open")
    elif "which tasks can you perform" in s:
        x = ["open apps","search websites","play music"]
        speak(f"I can {x} for you. You can always add more features or tasks for me")
#tells about the assitant

# def data(s):
#     recWord = s.split()
#     for index, item in df.iterrows():
#         x = item['Keyword'].lower()
#         for i in recWord:
#             if "kaun" in recWord:
#                 if i in x:
#                     y = item['Description']
#                     speak(y)
#retrives user data from files

def interact(s):
    if "hello" in s:
        msg = "hello Pulkit"
        speak(msg)
    elif "tell me about yourself" in s:
        msg = "I am shin-chan, a virtual assistant created by Pulkit. I can perform various tasks for you for example open apps, play music, search wikipedia, or open websites in browser. You can always add more tasks for me whenever you like!"
        speak(msg)
    elif "open a website" in s:
        speak("which website would you like to open")
    elif "open an app" in s:
        speak("which website would you like to app")
    elif "can you set a reminder" in s:
        print("Yes i can set any kind for reminder for you, you can also change the title, and message in the reminders.")
# function for simple interactions with the assistent

def reminders(s):
    if "set a reminder" in s:   
        if 'yes' in s:
            print("Set your alarm settings")
            hour = int(input("Hour: "))
            mint = int(input("Minutes: "))
            sec = int(input("Second: "))
    #     notification.notify(
    #         title = "Title",
    #         message = "Message",
    #         # app_icon = ""
    #         timeout = 10
    #     )
    #     time.sleep(60*60)
    # H = int(time.strft('%H'))
    # M = int(time.strft('%M'))
    
#reminder function 

def aboutTime(s):
    if "what is the time" in s:
        H = int(time.strftime('%H'))
        M = int(time.strftime('%M'))
        if H >= 12 and H <= 24:
            msg = (f"The current time is {H} hour {M}minutes")
            engine.say(msg)
            engine.runAndWait()
            print(msg)
        elif H >=0 and H < 12:
            msg = (f"The current time is {H} hour {M}minutes")
            engine.say(msg)
            engine.runAndWait()
            print(msg)
# gives current time 

def Wikipedia(s):
    if "wikipedia" in s:
            speak("Searching wikipedia...")
            query = s.replace("wikipedia","")
            results = wikipedia.summary(query, sentences=3)
            speak("According to wikipedia...")
            print(results)
            speak(results)       
# searches through wikipedia

# def searchWeb(s):
    # chrome_path = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    # webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))

    # Get user input for search query
    # search_query = input("Enter your search query: ")

    # Construct Google search URL
    # search_url = f"https://www.google.com/search?q={search_query.replace(' ', '+')}"

    # Open in Chrome
    # webbrowser.get('chrome').open(search_url)

    # df = pd.read_csv("D:\Jarvis Project\data.csv")
    # x = s.split()
    # for index, item in df.iterrows():
    #     app = item['Name'].lower()
    #     for i in x:
    #         if i in app:
    #             webbrowser.get('chrome').open(item['Link'])
# opens websites

def openFunction(s):
    if "open" in s:
        s =s.split()
        for i in s:
            open(i)
        for i in range(len(s)-1):
            try:
                open(f"{s[i]+' '+s[i+1]}")
            except Exception as e:
                print("Please repeat the name of the app",e)
        for i in range(len(s)-1):
            try:
                open(f"{s[i-1]+' '+s[i]+' '+s[i+1]}")
            except Exception as e:
                print("Please repeat the name of the app",e)
               
# opens asked applications

def closeFunction(s):
    if "close notepad" in s:
        os.system("TASKKILL /F /im NOTEPAD.exe")
    elif "close youtube" in s:
        os.system("TASKKILL /F /im chrome.exe ")
    elif "close google" in s:
        os.system("TASKKILL /F /im chrome.exe ")
    elif "close vs code" in s:
        os.system("TASKILL /F /im electron.exe")   
# closes asked applications


def quit(s):
    if "ruk jao" == s:
        exit()
    elif "ruk ja" == s:
        exit()
    elif "stop" in s:
        exit()
    elif "shin-chan stop"==s:
        exit()  
    elif "top" == s:
        exit()  
# allows to stop the assistant or end interaction with the assistant

if __name__ == '__main__':
   begin()
   while True:
        query = takeCommand()
        #logic for excuting task based on query
        if query:
            query = query.lower()
            aboutAssitant(query)
            interact(query)
            aboutTime(query)
            openFunction(query)
            closeFunction(query)
            Wikipedia(query)
            quit(query)
        # https://www.nylas.com/blog/packaging-deploying-python/