# core/tts_engine.py

import pyttsx3
import threading


class TTSEngine:
    def __init__(self, rate=170, volume=1.0):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", rate)
        self.engine.setProperty("volume", volume)

        self._lock = threading.Lock()
        self._speaking = False

    def _speak_blocking(self, text: str):
        with self._lock:
            self._speaking = True
            self.engine.say(text)
            self.engine.runAndWait()
            self._speaking = False

    def speak(self, text: str):
        """
        Speak text asynchronously.
        """
        self.stop()  # 🔥 stop any previous speech
        t = threading.Thread(
            target=self._speak_blocking,
            args=(text,),
            daemon=True
        )
        t.start()

    def stop(self):
        """
        Immediately stop speaking.
        """
        with self._lock:
            if self._speaking:
                self.engine.stop()
                self._speaking = False