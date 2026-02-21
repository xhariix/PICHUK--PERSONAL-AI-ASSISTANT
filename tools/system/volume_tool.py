# tools/system/volume_tool.py
import subprocess
from tools.base_tool import BaseTool


class VolumeTool(BaseTool):
    name = "volume"

    def run(self, intent: dict) -> str:
        action = intent.get("action")

        try:
            if action == "up":
                subprocess.run(
                    ["powershell", "-Command",
                     "(Get-WmiObject -Class Win32_SoundDevice)"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
                subprocess.run(
                    ["powershell", "-Command",
                     "$obj = New-Object -ComObject WScript.Shell; "
                     "1..5 | ForEach-Object { $obj.SendKeys([char]175) }"]
                )
                return "🔊 Volume increased."

            if action == "down":
                subprocess.run(
                    ["powershell", "-Command",
                     "$obj = New-Object -ComObject WScript.Shell; "
                     "1..5 | ForEach-Object { $obj.SendKeys([char]174) }"]
                )
                return "🔉 Volume decreased."

            if action == "mute":
                subprocess.run(
                    ["powershell", "-Command",
                     "$obj = New-Object -ComObject WScript.Shell; "
                     "$obj.SendKeys([char]173)"]
                )
                return "🔇 Volume muted."

            if action == "unmute":
                subprocess.run(
                    ["powershell", "-Command",
                     "$obj = New-Object -ComObject WScript.Shell; "
                     "$obj.SendKeys([char]173)"]
                )
                return "🔊 Volume unmuted."

            return "⚠️ Volume action not recognized."

        except Exception as e:
            return f"❌ Volume control failed: {e}"