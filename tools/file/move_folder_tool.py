import os
from tools.base_tool import BaseTool

class RenameFolderTool(BaseTool):
    name = "rename_folder"

    def run(self, intent: dict) -> str:
        src = intent["args"].get("source")
        dst = intent["args"].get("destination")

        if not src or not dst:
            return "❌ Source or destination missing."

        try:
            os.rename(src, dst)
            return f"✏️ Folder renamed to: {dst}"
        except Exception as e:
            return f"❌ Rename failed: {e}"