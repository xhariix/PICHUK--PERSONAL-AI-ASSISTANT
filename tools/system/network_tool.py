import subprocess
from tools.base_tool import BaseTool

class NetworkTool(BaseTool):
    name = "network"

    def run(self, intent: dict) -> str:
        action = intent.get("action")

        if action == "wifi_on":
            subprocess.run(["netsh", "interface", "set", "interface", "Wi-Fi", "enable"])
            return "Wi-Fi enabled."

        if action == "wifi_off":
            subprocess.run(["netsh", "interface", "set", "interface", "Wi-Fi", "disable"])
            return "Wi-Fi disabled."

        return "Network command not recognized."