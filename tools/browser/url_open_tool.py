import pyautogui
import time
from tools.base_tool import BaseTool


class URLOpenTool(BaseTool):
    name = "open_url"

    def run(self, intent: dict) -> str:
        url = intent.get("url")
        if not url:
            return "❌ No URL provided."

        if not url.startswith("http"):
            url = "https://" + url

        time.sleep(0.3)
        pyautogui.hotkey("ctrl", "l")
        time.sleep(0.1)
        pyautogui.write(url, interval=0.03)
        pyautogui.press("enter")

        return f"🌍 Opened {url}"