import os
from tools.base_tool import BaseTool
from config.allowlist import ALLOWED_APPS


class OpenAppTool(BaseTool):
    name = "open_app"

    def run(self, intent: dict) -> str:
        text = intent.get("raw", "").lower()

        for keyword, exe in ALLOWED_APPS.items():
            if keyword in text:
                try:
                    os.startfile(exe)
                    return f"✅ Opened {keyword}."
                except Exception as e:
                    return f"❌ Failed to open {keyword}: {e}"

        return "🚫 This application is not allowed."