from flask import Flask, render_template, request, jsonify
import logging
from language_detector import detect_language
from translator import translate_to_english, translate_to_original
from chatbot import get_chatbot_response

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    if not data or "message" not in data:
        return jsonify({"error": "Invalid request, 'message' field is required"}), 400

    user_input = data.get("message")
    target_lang = data.get("target_lang", "auto")
    history = data.get("history", [])

    lang = detect_language(user_input)
    english_text = translate_to_english(user_input)
    
    bot_response = get_chatbot_response(english_text, history)
    
    out_lang = lang if target_lang == "auto" else target_lang
    final_response = translate_to_original(bot_response, out_lang)

    return jsonify({
        "language": lang,
        "response": final_response
    })

if __name__ == "__main__":
    app.run(debug=True)
