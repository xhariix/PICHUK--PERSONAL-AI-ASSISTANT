import pyautogui
import time
from tools.base_tool import BaseTool


class TabControlTool(BaseTool):
    name = "tab_control"

    def run(self, intent: dict) -> str:
        action = intent.get("action")

        time.sleep(0.1)  # allow focus to settle

        if action == "new_tab":
            pyautogui.hotkey("ctrl", "t")
            return "🆕 Opened a new tab."

        if action == "close_tab":
            pyautogui.hotkey("ctrl", "w")
            return "❌ Closed the current tab."

        if action == "next_tab":
            pyautogui.hotkey("ctrl", "tab")
            return "➡️ Switched to next tab."

        if action == "previous_tab":
            pyautogui.hotkey("ctrl", "shift", "tab")
            return "⬅️ Switched to previous tab."

        if action == "reopen_tab":
            pyautogui.hotkey("ctrl", "shift", "t")
            return "♻️ Reopened the last closed tab."

        return "❌ Tab action not recognized."