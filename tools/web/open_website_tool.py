import webbrowser
from tools.base_tool import BaseTool

class OpenWebsiteTool(BaseTool):
    name = "open_website"

    def run(self, intent: dict) -> str:
        url = intent.get("url")
        if not url.startswith("http"):
            url = "https://" + url
        webbrowser.open(url)
        return f"Opened {url}."