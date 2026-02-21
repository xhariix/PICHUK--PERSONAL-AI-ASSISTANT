import subprocess
from tools.base_tool import BaseTool

class BrightnessTool(BaseTool):
    name = "brightness"

    def run(self, intent: dict) -> str:
        level = intent.get("level")
        if level is None:
            return "Brightness level missing."

        subprocess.run([
            "powershell", "-Command",
            f"(Get-WmiObject -Namespace root/WMI "
            f"-Class WmiMonitorBrightnessMethods)"
            f".WmiSetBrightness(1,{level})"
        ])
        return f"Brightness set to {level}%."