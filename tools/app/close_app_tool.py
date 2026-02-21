import subprocess
from tools.base_tool import BaseTool
from config.allowlist import ALLOWED_APPS


class CloseAppTool(BaseTool):
    name = "close_app"

    def run(self, intent: dict) -> str:
        text = intent.get("raw", "").lower()

        for keyword, exe in ALLOWED_APPS.items():
            if keyword in text:
                try:
                    subprocess.run(
                        ["taskkill", "/f", "/im", exe],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL
                    )
                    return f"✅ Closed {keyword}."
                except Exception:
                    return f"❌ Failed to close {keyword}."

        return "🚫 This application is not allowed to be closed."