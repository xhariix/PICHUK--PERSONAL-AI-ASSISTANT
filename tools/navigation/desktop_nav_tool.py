import pyautogui
from tools.base_tool import BaseTool


class DesktopNavTool(BaseTool):
    name = "desktop_nav"

    def run(self, intent: dict) -> str:
        pyautogui.hotkey("win", "d")
        return "🖥 Switched to desktop."