from pyttsx3 import init
from speech_recognition import Recognizer, Microphone
from datetime import datetime
from random import choice

engine = init()
engine.say("Sono Tony Stark, il tuo assistente vocale, come posso aiutarti?")
engine.runAndWait()
r = Recognizer()

with Microphone() as source:
    print("pronto ad ascoltare....")
    audio = r.listen(source)
    testo = r.recognize_google(audio, language = "it-IT")
    risposta = "prego signore, mi dica tutto..."
    print(testo)
    if "sugo" in testo:
            with open("pasta con il sugo.txt", "w") as f:
                f.write("https://ricette.giallozafferano.it/Spaghetti-al-pomodoro.html")
            risposta = "Signore ho trovato la ricetta per la pasta con il pomodoro, buon appetito!"
    if "pesto" in testo:
            with open("pasta con il pesto.txt", "w") as f:
                f.write("https://ricette.giallozafferano.it/Bavette-al-pesto.html")
            risposta = "Signore ho trovato la ricetta per la pasta con il pesto, buon appetito!"
    elif ["stupido", "cretino", "non sai nulla"] in testo:
        risposta = "Signore ma cosa dice queste brutte parole le lasci a chi e' maleducato.... non le dica lei"
    elif any(parola in testo for parola in ["ore", "ora", "orario"]):
        risposta = f"sonole le ore {datetime.now().strftime('%H e %M')}"
    elif testo.startsWith(("cosa", "come", "quanto")):
        risposta = choice(["e che ne so", "chiedi ad Alexa", "ma che te ne frega"])
    engine.say(risposta)
    engine.runAndWait()