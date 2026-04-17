import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
from deep_translator import GoogleTranslator
import numpy as np
import time
import os
import random

def gioca():
    translator = GoogleTranslator(source='it', target='en')
    recognizer = sr.Recognizer()
    
    # Parametri audio
    fs = 44100 
    secondi = 3 
    filename = "temp_audio.wav"

    # Lista parole 
    parole_it = [
        "Mela", "Libro", "Gatto", "Cielo", "Computer", 
        "Scarpe", "Orologio", "Bottiglia", "Montagna", "Scuola",
        "Pane", "Finestra", "Viaggio", "Sorriso", "Canzone",
        "Albero", "Macchina", "Delfino", "Farfalla", "Ponte"
    ]
    
    
    random.shuffle(parole_it)

    print("="*40)
    print("BENVENUTO ALLA VOICE CHALLENGE!")
    print("="*40)
    print(f"Istruzioni: Ti darò una parola in italiano.")
    print(f"Hai {secondi} secondi per dire la traduzione in inglese.")
    print("="*40)

    punteggio = 0
    totale_domande = 5 

    for i in range(totale_domande):
        parola = parole_it[i]
        
        # Traduzione automatica della parola
        traduzione_corretta = translator.translate(parola).lower()
        
        print(f"\n Parola {i+1}/{totale_domande}: **{parola.upper()}**")
        input("Premi [INVIO] quando sei pronto a parlare...")
        
        print("ASCOLTO... (Parla ora!)")
        # Registrazione
        audio_raw = sd.rec(int(secondi * fs), samplerate=fs, channels=1)
        sd.wait()
        
        # FIX FORMATO: Conversione in PCM 16-bit per SpeechRecognition
        audio_pcm = (audio_raw * 32767).astype(np.int16)
        write(filename, fs, audio_pcm)

        print("Analisi pronuncia...")
        
        try:
            with sr.AudioFile(filename) as source:
                audio_data = recognizer.record(source)
                # Riconoscimento vocale
                risposta_utente = recognizer.recognize_google(audio_data, language="en-US").lower()
                
                print(f"Ho capito: '{risposta_utente}'")

                if risposta_utente == traduzione_corretta:
                    print("ECCELLENTE! +1 Punto")
                    punteggio += 1
                else:
                    print(f"SBAGLIATO! La traduzione era '{traduzione_corretta}'.")
            
        except sr.UnknownValueError:
            print("Non ho capito nulla... prova a scandire meglio le parole!")
        except sr.RequestError:
            print("Errore di connessione: controlla internet.")
        except Exception as e:
            print(f"Errore imprevisto: {e}")

        time.sleep(1)

    # Risultato finale
    print("\n" + "="*40)
    print(f"GIOCO FINITO!")
    print(f"Il tuo punteggio: {punteggio}/{totale_domande}")
    
    percentuale = (punteggio / totale_domande) * 100
    if percentuale == 100:
        print("🏆 Livello: Madrelingua!")
    elif percentuale >= 60:
        print("🥈 Livello: Molto buono!")
    else:
        print("🥉 Livello: Bisogna ripassare!")
    print("="*40)
    
    # Pulizia file temporaneo
    if os.path.exists(filename):
        os.remove(filename)

if __name__ == "__main__":
    gioca()