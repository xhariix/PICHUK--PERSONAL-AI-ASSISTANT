import time
import pyautogui
from tools.base_tool import BaseTool


class TypeTextTool(BaseTool):
    name = "type_text"

    def run(self, intent: dict) -> str:
        raw = intent.get("raw", "").lower()

        if "type" not in raw:
            return "❌ What should I type?"

        content = raw.split("type", 1)[1].strip()

        if not content:
            return "❌ No text provided to type."

        time.sleep(0.5)  # allow user to focus the target window
        pyautogui.write(content, interval=0.04)

        return "✍️ Typed the text."