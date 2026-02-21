from tools.base_tool import BaseTool

class UpdateFileTool(BaseTool):
    name = "update_file"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")
        content = intent["args"].get("content")

        if not path or content is None:
            return "❌ Path or content missing."

        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            return f"✏️ File updated: {path}"
        except Exception as e:
            return f"❌ Update failed: {e}"