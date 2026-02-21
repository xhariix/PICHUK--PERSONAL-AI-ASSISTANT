import difflib

DANGEROUS_KEYWORDS = [
    "rm -rf",
    "del /f",
    "format",
    "shutdown",
    "powershell -command"
]

COMMON_COMMANDS = [
    "python",
    "pip",
    "git",
    "code",
    "chrome",
    "notepad"
]

def validate_intent(intent: dict) -> dict:
    text = intent["raw"]

    # 1️⃣ Dangerous command detection
    for word in DANGEROUS_KEYWORDS:
        if word in text:
            return {
                "safe": False,
                "reason": f"Dangerous command detected: {word}"
            }

    # 2️⃣ Typo detection (simple)
    words = text.split()
    suggestions = {}

    for w in words:
        match = difflib.get_close_matches(w, COMMON_COMMANDS, n=1, cutoff=0.8)
        if match and match[0] != w:
            suggestions[w] = match[0]

    return {
        "safe": True,
        "suggestions": suggestions
    }
