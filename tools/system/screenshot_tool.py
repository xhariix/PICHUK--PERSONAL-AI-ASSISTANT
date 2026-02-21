import pyautogui
import time
from tools.base_tool import BaseTool

class ScreenshotTool(BaseTool):
    name = "screenshot"

    def run(self, intent: dict) -> str:
        filename = f"screenshot_{int(time.time())}.png"
        pyautogui.screenshot(filename)
        return f"Screenshot saved as {filename}."