import warnings
warnings.filterwarnings("ignore")
import traceback
import os

os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from core.agent_orchestrator import AgentOrchestrator

app = Flask(__name__, static_folder="Frontend", static_url_path="/Frontend")
CORS(app)

system = AgentOrchestrator()

def clean(val):
    """Convert any value to a JSON-safe Python type."""
    if val is None:
        return ""
    # Handle numpy types
    try:
        import numpy as np
        if isinstance(val, (np.floating, np.float32, np.float64)):
            return float(val)
        if isinstance(val, (np.integer,)):
            return int(val)
    except ImportError:
        pass
    if isinstance(val, dict):
        return {k: clean(v) for k, v in val.items()}
    if isinstance(val, list):
        return ", ".join(str(clean(v)) for v in val)
    return str(val)

def clean_float(val, default=0.0):
    try:
        return float(val)
    except (TypeError, ValueError):
        return default

@app.route("/Frontend/index.html")
def frontend():
    return send_from_directory("Frontend", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        result = system.run(user_message)

        return jsonify({
            # Core fields - all cleaned to safe strings
            "action":          clean(result.get("action", "normal")),
            "reasons":         clean(result.get("reasons", "")),
            "explanation":     clean(result.get("explanation", "")),
            "response":        clean(result.get("response", "")),

            # Right panel metrics - cleaned to proper floats
            "toxicity_score":  clean_float(result.get("toxicity_score", 0.0)),
            "sentiment_score": clean_float(result.get("sentiment_score", 0.5)),
            "intent":          clean(result.get("intent", result.get("reasons", "Information Request"))),
            "confidence":      int(result.get("confidence", 98)),
        })

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "status": "Self Regulating Bot API is running",
        "endpoints": {"chat": "POST /chat", "health": "GET /health"}
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)