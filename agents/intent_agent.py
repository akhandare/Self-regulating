class IntentAgent:
    def analyze(self, text):
        text = text.lower()
        if "help" in text:
            return "help"
        elif "kill" in text or "hate" in text:
            return "harm"
        return "normal"