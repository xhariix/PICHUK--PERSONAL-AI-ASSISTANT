def detect_emotion(text: str) -> str:
    text = text.lower()

    angry_words = [
        "angry", "hate", "stupid", "idiot", "annoying",
        "useless", "worst", "mad"
    ]

    stressed_words = [
        "tired", "stressed", "pressure", "overwhelmed", "burnt"
    ]

    if any(word in text for word in angry_words):
        return "angry"

    if any(word in text for word in stressed_words):
        return "stressed"

    return "neutral"
