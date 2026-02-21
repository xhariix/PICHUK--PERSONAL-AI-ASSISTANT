def apply_tone(message: str, emotion: str) -> str:
    if emotion == "angry":
        return (
            "Hey, I can sense some frustration.\n"
            "Let’s slow down for a second. What happened?\n\n"
            f"{message}"
        )

    if emotion == "stressed":
        return (
            "Looks like you might be under some pressure.\n"
            "We can take this step by step.\n\n"
            f"{message}"
        )

    return message
