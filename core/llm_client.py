# core/llm_client.py

import subprocess
import unicodedata

class LLMClient:
    """
    100% Local LLM client using Ollama. No internet required.
    """
    def __init__(self):
        self.model = "llama3.1" # Change this if your local model has a different name

    def _normalize_text(self, text: str) -> str:
        if not text:
            return ""
        text = unicodedata.normalize("NFKD", text)
        text = text.encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
        return text.strip()

    def generate(self, prompt: str) -> str:
        try:
            # Calls Ollama locally. Timeout set to 30 seconds so it never freezes your PC.
            result = subprocess.run(
                ["ollama", "run", self.model, prompt],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                encoding="utf-8",
                errors="ignore",
                timeout=30 
            )

            if result.returncode != 0:
                return "I encountered an error while thinking locally."

            return self._normalize_text(result.stdout.strip())

        except subprocess.TimeoutExpired:
            return "I took too long to think. Please try asking again."
        except Exception:
            return "I am having trouble connecting to Ollama right now."