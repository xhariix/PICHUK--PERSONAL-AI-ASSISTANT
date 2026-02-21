import pyautogui
import time
from tools.base_tool import BaseTool


class WhatsAppTool(BaseTool):
    name = "whatsapp"

    def run(self, intent: dict) -> str:
        action = intent.get("action")
        target = intent.get("target")
        message = intent.get("message")

        if action == "open":
            pyautogui.press("win")
            time.sleep(0.3)
            pyautogui.write("whatsapp")
            pyautogui.press("enter")
            return "💬 WhatsApp opened."

        if action == "message" and target and message:
            time.sleep(0.5)
            pyautogui.hotkey("ctrl", "f")
            pyautogui.write(target, interval=0.03)
            time.sleep(0.3)
            pyautogui.press("enter")
            time.sleep(0.3)
            pyautogui.write(message, interval=0.03)
            pyautogui.press("enter")
            return f"📨 Message sent to {target}"

        return "❌ WhatsApp command not understood."