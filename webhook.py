from flask import Flask, request
import os
from telegram import Bot

app = Flask(__name__)
bot = Bot(token=os.getenv("TELEGRAM_BOT_TOKEN"))

# Simulated in-memory user mapping
user_map = {}  # Format: {hash_id: telegram_chat_id}

@app.route('/register_user', methods=['POST'])
def register_user():
    data = request.json
    hash_id = data.get("hash_id")
    telegram_chat_id = data.get("chat_id")
    user_map[hash_id] = telegram_chat_id
    return "User linked", 200

@app.route('/postback', methods=['GET'])
def postback():
    event = request.args.get("event")
    hash_id = request.args.get("hash_id")
    chat_id = user_map.get(hash_id)

    if chat_id:
        if event == "registration":
            bot.send_message(chat_id=chat_id, text="✅ Registration successful! Now deposit ₹100 to unlock predictions.")
        elif event == "first_deposit":
            bot.send_message(chat_id=chat_id, text="💰 Deposit verified! Fetching your Mines prediction...")
            import main
            main.send_prediction(chat_id, bot)
        else:
            bot.send_message(chat_id=chat_id, text=f"ℹ️ Received event: {event}")
    return "OK", 200
