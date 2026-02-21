import pyperclip

class ClipboardTool:
    def copy(self, text: str) -> None:
        pyperclip.copy(text)