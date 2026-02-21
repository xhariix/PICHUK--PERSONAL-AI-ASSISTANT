import shutil
from tools.base_tool import BaseTool

class MoveFolderTool(BaseTool):
    name = "move_folder"

    def run(self, intent: dict) -> str:
        src = intent["args"].get("source")
        dst = intent["args"].get("destination")

        if not src or not dst:
            return "❌ Source or destination missing."

        try:
            shutil.move(src, dst)
            return f"📂 Folder moved to: {dst}"
        except Exception as e:
            return f"❌ Move failed: {e}"