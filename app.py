"""
Simple web chatbot powered by the Gemini API, served with Flask.

Setup:
    1. pip install -r requirements.txt
    2. Copy .env.example to .env and paste your Gemini API key in it
    3. python app.py
    4. Open http://localhost:5000 in your browser
"""

import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found. Add it to a .env file (see .env.example).")

genai.configure(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash"

app = Flask(__name__)

# In-memory chat sessions, keyed by a simple session id from the browser.
# Fine for a personal/local project; for multi-user production use a real session store.
chat_sessions = {}


def get_chat(session_id: str):
    if session_id not in chat_sessions:
        model = genai.GenerativeModel(MODEL_NAME)
        chat_sessions[session_id] = model.start_chat(history=[])
    return chat_sessions[session_id]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(force=True)
    message = (data.get("message") or "").strip()
    session_id = data.get("session_id", "default")

    if not message:
        return jsonify({"error": "Empty message"}), 400

    try:
        chat = get_chat(session_id)
        response = chat.send_message(message)
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
