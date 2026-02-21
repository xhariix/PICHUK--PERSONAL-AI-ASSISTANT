import pyperclip
from tools.base_tool import BaseTool


class GenerateAndClipboardTool(BaseTool):
    name = "generate_and_clipboard"

    def __init__(self, llm):
        self.llm = llm

    def run(self, intent: dict) -> str:
        prompt = intent.get("raw")
        if not prompt:
            return "❌ What should I write?"

        text = self.llm.generate(prompt)
        pyperclip.copy(text)

        return "📋 Content generated and copied to clipboard."