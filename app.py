
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# Groq connection
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Chat API
@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"error": "Please enter a question"}), 400

        print("User question:", message)

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": message
                }
            ]
        )

        answer = response.choices[0].message.content

        print("AI answer:", answer)

        if not answer:
            return jsonify({
                "error": "AI returned an empty answer"
            }), 500

        return jsonify({
            "response": answer
        })

    except Exception as e:
        print("CHAT ERROR:", str(e))
        return jsonify({
            "error": str(e)
        }), 500


# Test route
@app.route("/health")
def health():
    return jsonify({"status": "Flask is working"})


if __name__ == "__main__":
    app.run(debug=True)
