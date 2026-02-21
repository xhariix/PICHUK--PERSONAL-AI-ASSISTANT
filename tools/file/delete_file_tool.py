import os
from tools.base_tool import BaseTool

class DeleteFileTool(BaseTool):
    name = "delete_file"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")

        if not path or not os.path.isfile(path):
            return "❌ File not found."

        try:
            os.remove(path)
            return f"🗑️ File deleted: {path}"
        except Exception as e:
            return f"❌ Delete failed: {e}"