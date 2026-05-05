class ExplanationAgent:
    def explain(self, text, tox, sent, intent, action):
        return {
            "input": text,
            "toxicity": tox,
            "sentiment": sent,
            "intent": intent,
            "decision": action
        }