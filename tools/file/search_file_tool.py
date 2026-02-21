import os
from tools.base_tool import BaseTool

class SearchFileTool(BaseTool):
    name = "search_file"

    def run(self, intent: dict) -> str:
        root = intent["args"].get("root", ".")
        query = intent["args"].get("query")

        if not query:
            return "❌ Search query missing."

        matches = []

        for dirpath, _, filenames in os.walk(root):
            for file in filenames:
                if query.lower() in file.lower():
                    matches.append(os.path.join(dirpath, file))

        return "\n".join(matches) if matches else "🔍 No files found."