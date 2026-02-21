from tools.base_tool import BaseTool

class ReadFileTool(BaseTool):
    name = "read_file"

    def run(self, intent: dict) -> str:
        path = intent["args"].get("path")

        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            return f"❌ Read failed: {e}"