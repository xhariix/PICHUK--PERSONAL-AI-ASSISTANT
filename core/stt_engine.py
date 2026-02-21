# core/stt_engine.py

import speech_recognition as sr


class STTEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()

        print("🎤 Available microphones:")
        for i, name in enumerate(sr.Microphone.list_microphone_names()):
            print(f"  [{i}] {name}")

        # ✅ default microphone (change device_index if needed)
        self.microphone = sr.Microphone()

    def listen(self, timeout=5, phrase_time_limit=8):
        try:
            with self.microphone as source:
                print("🎧 Adjusting for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)

                print("🎧 Listening now...")
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )

            print("🧠 Recognizing speech...")
            text = self.recognizer.recognize_google(audio)
            print(f"✅ Recognized: {text}")
            return text

        except sr.WaitTimeoutError:
            print("❌ Timeout: No speech detected")
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
        except sr.RequestError as e:
            print(f"❌ Google STT error: {e}")
        except Exception as e:
            print(f"❌ STT Exception: {e}")

        return None