# core/intent_parser.py

def parse_intent(text: str) -> dict | None:
    if not text:
        return None

    raw = text.strip()
    lower = raw.lower()

    # =========================
    # TAB / NAVIGATION (GLOBAL)
    # =========================
    if "new tab" in lower:
        return {"type": "tab_control", "action": "new_tab", "raw": raw}

    if "close tab" in lower:
        return {"type": "tab_control", "action": "close_tab", "raw": raw}

    if "next tab" in lower:
        return {"type": "tab_control", "action": "next_tab", "raw": raw}

    if "previous tab" in lower or "back tab" in lower:
        return {"type": "tab_control", "action": "previous_tab", "raw": raw}

    # =========================
    # BROWSER
    # =========================
    if "browse" in lower or "search for" in lower:
        return {"type": "browse", "raw": raw}

    if "open website" in lower or lower.startswith("open http"):
        return {"type": "url_open", "raw": raw}

    # =========================
    # WRITING (LLM + ACTION)
    # =========================
    if any(word in lower for word in ["write an essay", "write a note", "write about"]):
        return {"type": "generate_and_type", "raw": raw}

    if "copy" in lower and any(word in lower for word in ["essay", "note", "paragraph"]):
        return {"type": "generate_and_clipboard", "raw": raw}

    # =========================
    # WHATSAPP / MESSAGING
    # =========================
    if "whatsapp" in lower:
        return {"type": "whatsapp", "raw": raw}

    # =========================
    # FILE SYSTEM
    # =========================
    if "search file" in lower or "find file" in lower:
        return {"type": "search_file", "raw": raw}

    # =========================
    # APP CONTROL
    # =========================
    if any(w in lower for w in ["open", "launch", "start"]):
        return {"type": "open_app", "raw": raw}

    if any(w in lower for w in ["close", "exit", "quit"]):
        return {"type": "close_app", "raw": raw}

    if "restart" in lower:
        return {"type": "restart_app", "raw": raw}

    if any(w in lower for w in ["switch to", "go to", "focus"]):
        return {"type": "switch_app", "raw": raw}

    if "is running" in lower:
        return {"type": "check_app_running", "raw": raw}

    # =========================
    # TEXT INPUT
    # =========================
    if lower.startswith("type ") or " type " in lower:
        return {"type": "type_text", "raw": raw}

    # =========================
    # SYSTEM
    # =========================
    if any(w in lower for w in ["volume", "mute", "sound"]):
        return {"type": "volume", "raw": raw}

    if "brightness" in lower:
        return {"type": "brightness", "raw": raw}

    if any(w in lower for w in ["wifi", "bluetooth", "network"]):
        return {"type": "network", "raw": raw}

    if "screenshot" in lower:
        return {"type": "screenshot", "raw": raw}

    if "screen record" in lower:
        return {"type": "screen_record", "raw": raw}

    # =========================
    # WEB
    # =========================
    if "google" in lower or "search" in lower:
        return {"type": "google_search", "raw": raw}

    if "download" in lower:
        return {"type": "download_file", "raw": raw}

    # =========================
    # FALLBACK → LLM
    # =========================
    return {"type": "llm", "raw": raw}