import pyautogui
import time
from tools.base_tool import BaseTool
from config.allowlist import ALLOWED_APPS


class SwitchAppTool(BaseTool):
    name = "switch_app"

    def run(self, intent: dict) -> str:
        text = intent.get("raw", "").lower()

        for keyword in ALLOWED_APPS.keys():
            if keyword in text:
                pyautogui.keyDown("alt")
                pyautogui.press("tab")
                time.sleep(0.2)
                pyautogui.keyUp("alt")
                return f"🔁 Switched application."

        return "🚫 Could not switch application."