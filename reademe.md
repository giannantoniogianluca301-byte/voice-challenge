# Progetto: Voice Challenge

Questo è un gioco creato in Python che ti aiuta a ripassare l'inglese usando il microfono del computer.

### Cosa fa il gioco?
1.  Ti mostra una **parola in italiano** sullo schermo.
2.  Ti chiede di **dire la traduzione** in inglese a voce alta.
3.  Usa l'intelligenza artificiale per **ascoltare la tua voce**.
4.  Ti dice subito se la tua pronuncia e la traduzione sono **corrette**.
5.  Alla fine ti dà un **punteggio totale** in base a quante ne hai indovinate.

### Come funziona (Logica del codice)
Il programma segue questi passaggi ogni volta che appare una parola:

* **Traduzione:** Usa la libreria `deep-translator` per sapere in automatico qual è la risposta giusta.
* **Registrazione:** Quando premi Invio, la libreria `sounddevice` attiva il microfono e registra per 3 secondi.
* **Conversione Audio:** I dati del microfono vengono trasformati in un formato leggibile (PCM 16-bit) grazie a `numpy`. Senza questo passaggio, il computer non capirebbe l'audio.
* **Riconoscimento Vocale:** Il file audio viene inviato a `SpeechRecognition`, che usa i server di Google per trasformare quello che hai detto in testo scritto.
* **Controllo:** Il programma confronta il testo che ha "sentito" con la traduzione corretta. Se sono uguali, vinci un punto!