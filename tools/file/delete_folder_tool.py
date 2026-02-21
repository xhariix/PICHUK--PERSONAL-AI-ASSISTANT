import os
from tools.base_tool import BaseTool

class CreateFolderTool(BaseTool):
    name = "create_folder"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")

        if not path:
            return "❌ Folder path not provided."

        try:
            os.makedirs(path, exist_ok=True)
            return f"✅ Folder created: {path}"
        except Exception as e:
            return f"❌ Failed to create folder: {e}"