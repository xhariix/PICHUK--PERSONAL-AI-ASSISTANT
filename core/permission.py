# core/permission.py

# Intents that are completely blocked
BLOCKED_INTENTS = {
    "delete_all",
    "format_disk",
    "shutdown_system"
}

# Intents that require user confirmation
CONFIRMATION_REQUIRED = {
    "send_message"
}

def check_permission(intent: dict) -> dict:
    intent_type = intent["type"]

    if intent_type in BLOCKED_INTENTS:
        return {
            "allowed": False,
            "reason": "This action is permanently blocked for safety."
        }

    if intent_type in CONFIRMATION_REQUIRED:
        return {
            "allowed": True,
            "needs_confirmation": True
        }

    return {
        "allowed": True,
        "needs_confirmation": False
    }
