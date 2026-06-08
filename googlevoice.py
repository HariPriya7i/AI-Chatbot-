import speech_recognition as sr
import webbrowser

r = sr.Recognizer()

# First, list available microphones to find correct index
print("Available microphones:")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"  {index}: {name}")

# Use default microphone (no device_index)
with sr.Microphone() as source:
    print("\nAdjusting for ambient noise... please wait")
    r.adjust_for_ambient_noise(source, duration=1)
    print("Speak now!")
    
    try:
        audio = r.listen(source, timeout=5, phrase_time_limit=10)
        print("Recognizing...")
        text = r.recognize_google(audio)
        print("You said: {}".format(text))
        
        url = 'https://www.google.co.in/search?q='
        search_url = url + text.replace(" ", "+")
        webbrowser.open(search_url)
        
    except sr.WaitTimeoutError:
        print("No speech detected within timeout")
    except sr.UnknownValueError:
        print("Could not understand the audio")
    except sr.RequestError as e:
        print(f"Google API error: {e}")