import webbrowser
from tools.base_tool import BaseTool

class GoogleSearchTool(BaseTool):
    name = "google_search"

    def run(self, intent: dict) -> str:
        query = intent.get("query")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for {query}."