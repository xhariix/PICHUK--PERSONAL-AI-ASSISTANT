import shutil
import os
from tools.base_tool import BaseTool

class DeleteFolderTool(BaseTool):
    name = "delete_folder"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")

        if not path or not os.path.isdir(path):
            return "❌ Folder not found."

        try:
            shutil.rmtree(path)
            return f"🗑️ Folder deleted: {path}"
        except Exception as e:
            return f"❌ Failed to delete folder: {e}"