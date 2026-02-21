import requests
from tools.base_tool import BaseTool

class DownloadFileTool(BaseTool):
    name = "download"

    def run(self, intent: dict) -> str:
        url = intent.get("url")
        filename = url.split("/")[-1]

        r = requests.get(url)
        with open(filename, "wb") as f:
            f.write(r.content)

        return f"Downloaded {filename}."