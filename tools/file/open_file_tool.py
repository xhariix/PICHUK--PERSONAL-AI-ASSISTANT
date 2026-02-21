import os
from tools.base_tool import BaseTool

class OpenFileTool(BaseTool):
    name = "open_file"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")

        if not path:
            return "❌ File path missing."

        try:
            os.startfile(path)
            return f"📄 Opened file: {path}"
        except Exception as e:
            return f"❌ Open failed: {e}"