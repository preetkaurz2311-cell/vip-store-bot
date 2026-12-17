
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("🛒 Buy Now (UPI)", callback_data="buy"),
        InlineKeyboardButton("🎁 DEMO", callback_data="demo"),
        InlineKeyboardButton("👤 My Plan", callback_data="plan"),
        InlineKeyboardButton("💬 Contact Support", callback_data="support")
    )

    bot.send_message(
        message.chat.id,
        "Welcome to VIP Store 👑🍑\n\n"

The Ultimate destination for premium entertainment 👍\n\n"

Exclusive VIP Access 👑🍑\n"
Click Below To See Plan 🔽🔽\n\nChoose an option below:",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):
    if call.data == "buy":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "Subscription plans coming soon.")
    elif call.data == "demo":
        bot.answer_callback_query(call.id, "Demo information coming soon.")
    elif call.data == "plan":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "You have no active subscription.")
    elif call.data == "support":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "Contact support.")

bot.infinity_polling()
