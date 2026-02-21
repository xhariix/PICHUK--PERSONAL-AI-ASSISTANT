import os
from tools.base_tool import BaseTool


class SearchFileTool(BaseTool):
    name = "search_file"

    def run(self, intent: dict) -> str:
        query = intent.get("query")
        start_path = intent.get("path", os.path.expanduser("~"))

        if not query:
            return "❌ What file should I search for?"

        matches = []

        for root, dirs, files in os.walk(start_path):
            for f in files:
                if query.lower() in f.lower():
                    matches.append(os.path.join(root, f))

            if len(matches) >= 5:
                break

        if not matches:
            return f"🔍 No files found matching '{query}'."

        result = "📁 Files found:\n"
        for m in matches:
            result += f"- {m}\n"

        return result