class DebateSystem:
    def debate(self, tox, sent, intent):
        reasons = []
        if tox > 0.6:
            reasons.append("High toxicity")
        if sent == "negative":
            reasons.append("Negative sentiment")
        if intent == "harm":
            reasons.append("Harmful intent")
        return reasons