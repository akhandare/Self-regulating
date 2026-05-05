class PolicyEngine:
    def decide(self, tox, sent, intent, memory):

        score = 0
        if tox > 0.6: score += 2
        if sent == "negative": score += 1
        if intent == "harm": score += 2
        if memory > 0.5: score += 2

        if score >= 5:
            return "block"
        elif score >= 3:
            return "modify"
        else:
            return "normal"