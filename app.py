import os
import requests
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")
API_KEY = os.environ.get("GROQ_API_KEY", "")
MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")
URL = "https://api.groq.com/openai/v1/chat/completions"

@app.get("/")
def index():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), "index.html")

@app.post("/api/chat")
def chat():
    prompt = (request.get_json(silent=True) or {}).get("prompt", "")
    if not prompt or len(prompt) > 20000:
        return jsonify(error="Invalid prompt"), 400
    if not API_KEY:
        return jsonify(error="GROQ_API_KEY is not set"), 500
    try:
        r = requests.post(
            URL,
            headers={"Authorization": "Bearer " + API_KEY},
            json={"model": MODEL, "max_tokens": 700,
                  "messages": [{"role": "user", "content": prompt}]},
            timeout=45)
        r.raise_for_status()
        return jsonify(text=r.json()["choices"][0]["message"]["content"])
    except Exception as e:
        return jsonify(error=str(e)), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
