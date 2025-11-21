import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 145) # Velocidad 
    engine.setProperty('volume', 1) # Volumen (0.0 a 1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id) # 0 Español, 1 Inglés (Ambas femeninas)
    text = text

    engine.say(text)
    engine.runAndWait()