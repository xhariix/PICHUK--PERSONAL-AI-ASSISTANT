import pyautogui
from tools.base_tool import BaseTool


class WindowSwitchTool(BaseTool):
    name = "window_switch"

    def run(self, intent: dict) -> str:
        pyautogui.keyDown("alt")
        pyautogui.press("tab")
        pyautogui.keyUp("alt")
        return "🪟 Switched window."