import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import musiclibrary
# import pyaudio

recognizer = sr.Recognizer()

engine =  pyttsx3.init()

def speak(text):
    engine = pyttsx3.init("sapi5")

    engine.say(text)

    engine.runAndWait()
    engine.stop()

speak(" Hello sir  ")    



def command():

      try:
      
         with sr.Microphone() as source:
          print("Hearing....")
          audio =recognizer.listen(source , timeout=3 , phrase_time_limit=5 )
          word=recognizer.recognize_google(audio)

         return word.lower()

 #  if(word.lower() == "chatbot"):
#     speak("yes sir")

      except sr.WaitTimeoutError:
          print("No voice detected ")
          return ""

      except sr.UnknownValueError:
          print("Sorry , I could not understand ")
          return ""
      except sr.RequestError:
          print("Internet and Goggle is recognition error ")
          return ""

      except Exception as e:
          print("Error" ,e)
          return ""
          
     
       
def run_assisant():
    while True:

        word = command()
        if not word:
            continue
        print("you said:" , word)

        if "hello assistant" in word:
            print("hello condition is working")
            speak("Hello sir")

        elif "time" in word:    
            
            current_time = datetime.datetime.now().strftime("%I : %M , %p")
            speak(f"The current time is : {current_time}")

        elif "date" in word:

            current_date =datetime.datetime.now().strftime("%d / %m / %Y")

            speak(f"The current date is:{current_date}")

        elif "weather" in word:
            webbrowser.open("https://www.google.com/search?q=weather+today")  

        elif "open youtube" in word:
            webbrowser.open("http://youtube.com")    

        elif "open brave" in word:
            webbrowser.open("http://brave.com")


        elif "open claude" in word:
            webbrowser.open("http://claude.com")


        elif "open telegram" in word:
            webbrowser.open("http://telegram.com")


        elif "open google" in word:
            webbrowser.open("http://google.com")

        elif "exit" in word or "quit" in word:
            speak("Goodbye sir")
            break

        elif word.lower().startswith("play"):
            song = word.lower().replace("play", "", 1).strip()
            print(f"Searching song: '{song}'")

            link = musiclibrary.music.get(song)
            if link:
                webbrowser.open(link)
            else:
                speak(f"Sorry sir, {song} is not in my music library")

        else:
            speak(f"I didn't understand that command {word}")


run_assisant()

        



        
            

                