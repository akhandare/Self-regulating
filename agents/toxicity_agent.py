from transformers import pipeline
import pickle

class ToxicityAgent:
    def __init__(self):
        self.bert = pipeline("text-classification", model="unitary/toxic-bert")
        self.ml_model = pickle.load(open("models/toxicity_model.pkl","rb"))
        self.vectorizer = pickle.load(open("models/vectorizer.pkl","rb"))

    def analyze(self, text):
        bert = self.bert(text)[0]
        bert_score = bert["score"] if "toxic" in bert["label"].lower() else 0.1

        vec = self.vectorizer.transform([text])
        ml_score = self.ml_model.predict_proba(vec)[0][1]

        return (0.7 * bert_score) + (0.3 * ml_score)