# core/gemini_client.py

import os
from google import genai


class GeminiClient:
    def __init__(self):
        # TAG: configure Gemini client using env variable
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        # TAG: stable & widely supported model
        self.model = "gemini-2.5-flash"

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text