"""
Simple terminal chatbot powered by the Gemini API.

Setup:
    1. pip install -r requirements.txt
    2. Copy .env.example to .env and paste your Gemini API key in it
    3. python chatbot_cli.py
"""

import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("ERROR: GEMINI_API_KEY not found. Add it to a .env file (see .env.example).")
    sys.exit(1)

genai.configure(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash"  # fast + free-tier friendly; change if you prefer another model

model = genai.GenerativeModel(MODEL_NAME)
chat = model.start_chat(history=[])


def main():
    print("Gemini Chatbot (type 'exit' or 'quit' to stop)\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        try:
            response = chat.send_message(user_input)
            print(f"Gemini: {response.text}\n")
        except Exception as e:
            print(f"[Error contacting Gemini API: {e}]\n")


if __name__ == "__main__":
    main()
