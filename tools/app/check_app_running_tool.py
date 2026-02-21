import subprocess
from tools.base_tool import BaseTool
from config.allowlist import ALLOWED_APPS


class CheckAppRunningTool(BaseTool):
    name = "check_app_running"

    def run(self, intent: dict) -> str:
        text = intent.get("raw", "").lower()

        for keyword, exe in ALLOWED_APPS.items():
            if keyword in text:
                result = subprocess.run(
                    ["tasklist"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL,
                    text=True
                )
                if exe.lower() in result.stdout.lower():
                    return f"🟢 {keyword} is running."
                else:
                    return f"🔴 {keyword} is not running."

        return "🚫 This application is not allowed."