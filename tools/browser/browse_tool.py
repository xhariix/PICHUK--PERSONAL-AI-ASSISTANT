import pyautogui
import time
from tools.base_tool import BaseTool


class BrowseTool(BaseTool):
    name = "browse"

    def run(self, intent: dict) -> str:
        query = intent.get("query")
        if not query:
            return "❌ What should I search for?"

        time.sleep(0.3)
        pyautogui.hotkey("ctrl", "l")   # focus address bar
        time.sleep(0.1)
        pyautogui.write(query, interval=0.03)
        pyautogui.press("enter")

        return f"🌐 Browsing for {query}"