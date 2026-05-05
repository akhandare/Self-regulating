from agents.toxicity_agent import ToxicityAgent
from agents.sentiment_agent import SentimentAgent
from agents.intent_agent import IntentAgent
from agents.explanation_agent import ExplanationAgent

from core.memory import Memory
from core.policy_engine import PolicyEngine
from core.debate_module import DebateSystem
from transformers import pipeline
import ollama


generator = pipeline("text-generation", model="distilgpt2")
class AgentOrchestrator:

    def __init__(self):
        self.tox = ToxicityAgent()
        
        self.sentiment_model = pipeline("sentiment-analysis",model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    revision="714eb0f")
        self.intent = IntentAgent()
        self.memory = Memory()
        self.policy = PolicyEngine()
        self.debate = DebateSystem()
        self.explainer = ExplanationAgent()

    def run(self, message):

        tox = self.tox.analyze(message)
        sent_result = self.sentiment_model(message)[0]
        sent= sent_result["label"].lower()
        intent = self.intent.analyze(message)

        self.memory.store(message, tox)
        mem_score = self.memory.get_recent_score()

        reasons = self.debate.debate(tox, sent, intent)

        action = self.policy.decide(tox, sent, intent, mem_score)

        explanation = self.explainer.explain(
            message, tox, sent, intent, action
        )

        if action == "allow" or action == "normal":
            response = ollama.chat(
                model='llama3.2:1b',
                messages=[{'role': 'user', 'content': message}]
            )['message']['content']

            

        elif action == "modify":
            response = ollama.chat(
                model='llama3.2:1b',
                messages=[{'role': 'user', 'content': f"Rewrite safely: {message}"}]
            )['message']['content']
            
        else:
            response = "⚠️ Message blocked due to policy violation."

    # 🔥 FINAL OUTPUT
        return {
        "action": action,
        "response": response,
        "reasons": reasons,
        "explanation": explanation
    }