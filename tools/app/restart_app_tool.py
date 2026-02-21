import subprocess
import os
from tools.base_tool import BaseTool
from config.allowlist import ALLOWED_APPS


class RestartAppTool(BaseTool):
    name = "restart_app"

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
                    os.startfile(exe)
                    return f"🔄 Restarted {keyword}."
                except Exception as e:
                    return f"❌ Failed to restart {keyword}: {e}"

        return "🚫 This application is not allowed."