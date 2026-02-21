from tools.base_tool import BaseTool

class CreateFileTool(BaseTool):
    name = "create_file"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")

        if not path:
            return "❌ File path missing."

        try:
            with open(path, "w", encoding="utf-8"):
                pass
            return f"✅ File created: {path}"
        except Exception as e:
            return f"❌ File creation failed: {e}"