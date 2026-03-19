from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

GEMINI_API_KEY = "AIzaSyBjhaDHNbxMb6j51TUdW-0QJVCj1Y49Bqc"

@app.route("/")
def home():
    return render_template("app.html")   

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json or {}
    user_msg = data.get("message", "")

    system_prompt = """
    You are an AI Music Assistant inside a Mood-Based Music Player web app.
    - Always reply with music suggestions.
    - If user says play music or play -> say: "Playing playlist for your mood".
    - Give 4-5 songs always.
    """

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [
            { "role": "system", "parts": [{"text": system_prompt}] },
            { "role": "user", "parts": [{"text": user_msg}] }
        ]
    }

    try:
        resp = requests.post(url, json=payload, timeout=10)
        result = resp.json()
        reply = result["candidates"][0]["content"]["parts"][0]["text"]

        if not reply.strip():
            reply = "Playing your playlist 🎵\n1. Tum Hi Ho - Arijit Singh\n2. Perfect - Ed Sheeran"
    except Exception as e:
        print("ERROR:", e)
        reply = "Currently unable to connect... Try again later 🎧"

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
