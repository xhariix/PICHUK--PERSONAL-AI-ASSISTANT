import pyautogui
import time
from tools.base_tool import BaseTool


class GenerateAndTypeTool(BaseTool):
    name = "generate_and_type"

    def __init__(self, llm):
        self.llm = llm

    def run(self, intent: dict) -> str:
        prompt = intent.get("raw")
        if not prompt:
            return "❌ What should I write?"

        text = self.llm.generate(prompt)

        time.sleep(0.3)
        pyautogui.write(text, interval=0.01)

        return "✍️ Content generated and typed."