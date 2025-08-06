import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext, MessageHandler, Filters
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# In-memory storage (for testing only)
registered_users = {}
deposited_users = {}

def start(update: Update, context: CallbackContext):
    user = update.effective_user
    message = f"Hi {user.first_name}, welcome to SURE WIN MINES BOT 🎯\n\n"
    message += """🔥 Get LIVE MINES Predictions only if you:
✅ Register with our 1Win Link
✅ Use Promo Code: BETWIN190
✅ Deposit minimum ₹100 to activate the bot

⚠️ If you skip any step, bot won’t work!"""

    keyboard = [[InlineKeyboardButton("🔗 Register Now", url="https://1weaou.life/v3/aggressive-casino?p=2a8j")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    context.bot.send_message(chat_id=update.effective_chat.id, text=message, reply_markup=reply_markup)

def message_handler(update: Update, context: CallbackContext):
    chat_id = update.effective_chat.id
    text = update.message.text.strip()

    if text.isdigit() and len(text) in [6, 7, 8]:
        context.bot.send_message(chat_id=chat_id, text="🕵️ Verifying your 1Win ID manually... Please wait.")
        # Manual verification simulation
        context.bot.send_message(chat_id=chat_id, text="✅ Verification received. Now deposit ₹100 to continue.")
    else:
        context.bot.send_message(chat_id=chat_id, text="❌ Invalid 1Win ID. Please send a valid numeric ID.")

def send_prediction(chat_id, bot):
    import random
    positions = random.sample(range(1, 10), 3)
    board = ["🔳"] * 9
    for pos in positions:
        board[pos - 1] = "✅"

    msg = "🧨 MINES SIGNAL\nClick the following positions:\n"
    for i in range(0, 9, 3):
        msg += f"{board[i]} {board[i+1]} {board[i+2]}\n"

    bot.send_message(chat_id=chat_id, text=msg)

def main():
    updater = Updater(token=BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, message_handler))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
