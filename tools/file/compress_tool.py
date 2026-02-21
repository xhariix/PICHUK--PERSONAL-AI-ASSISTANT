import shutil
from tools.base_tool import BaseTool

class CompressTool(BaseTool):
    name = "compress"

    def run(self, intent: dict) -> str:
        source = intent["args"].get("source")
        output = intent["args"].get("output")

        if not source or not output:
            return "❌ Source or output missing."

        try:
            shutil.make_archive(output, 'zip', source)
            return f"🗜️ Compressed to: {output}.zip"
        except Exception as e:
            return f"❌ Compression failed: {e}"