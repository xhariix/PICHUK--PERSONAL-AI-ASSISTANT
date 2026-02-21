class Memory:
    def __init__(self):
        self.recent_intents = []
        self.preferences = {}
        self.stats = {}

        # 🆕 confirmation state
        self.pending_confirmation = None

    # ---------- Short-term ----------
    def remember_intent(self, intent_type: str):
        self.recent_intents.append(intent_type)
        if len(self.recent_intents) > 5:
            self.recent_intents.pop(0)

    # ---------- Long-term ----------
    def set_preference(self, key: str, value: str):
        self.preferences[key] = value

    def get_preference(self, key: str):
        return self.preferences.get(key)

    def increment_stat(self, key: str):
        self.stats[key] = self.stats.get(key, 0) + 1

    # ---------- Confirmation ----------
    def set_pending_confirmation(self, intent: dict):
        self.pending_confirmation = intent

    def clear_confirmation(self):
        self.pending_confirmation = None