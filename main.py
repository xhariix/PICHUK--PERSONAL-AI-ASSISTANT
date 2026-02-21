# main.py

import sys
import keyboard
from PySide6.QtWidgets import QApplication

from gui.main_window import PichukCore
from core.orchestrator import Orchestrator
from core.stt_engine import STTEngine


def main():
    app = QApplication(sys.argv)

    gui = PichukCore()
    gui.show()

    assistant = Orchestrator(gui=gui)
    stt = STTEngine()

    print("🎙 Press Ctrl + Space to speak")

    def on_hotkey():
        print("🎙 Listening...")
        text = stt.listen()
        if text:
            print(f"🗣 Heard: {text}")
            assistant.handle_input(text)

    keyboard.add_hotkey("ctrl+space", on_hotkey)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()