# core/ollama_client.py

import subprocess


class OllamaClient:
    def __init__(self, model: str = "llama3.1"):
        self.model = model

    def generate(self, prompt: str) -> str:
        """
        Calls Ollama safely on Windows with UTF-8 enforcement.
        """
        try:
            result = subprocess.run(
                ["ollama", "run", self.model, prompt],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                encoding="utf-8",      # 🔥 FORCE UTF-8
                errors="ignore",       # 🔥 IGNORE BAD BYTES
                timeout=90             # faster fail than 120
            )

            if result.returncode != 0:
                return "I encountered an error while thinking locally."

            return result.stdout.strip()

        except subprocess.TimeoutExpired:
            return "My local brain took too long to respond."

        except Exception:
            return "I had trouble reaching my local brain."