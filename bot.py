
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)

WELCOME_MESSAGE = """
🔥 WELCOME TO VIP STORE 🔥

Welcome! We're glad to have you here.

✨ Explore our available subscription plans.
🎯 Check out the demo before purchasing.
⚡ Get support whenever you need assistance.

👇 Select an option below to continue:
"""

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton(
            "🛒 Buy Now (UPI)",
            callback_data="buy"
        ),
        InlineKeyboardButton(
            "📺 DEMO",
            callback_data="demo"
        ),
        InlineKeyboardButton(
            "🔎 My Plan",
            callback_data="plan"
        ),
        InlineKeyboardButton(
            "💬 Contact Support",
            callback_data="support"
        )
    )

    bot.send_message(
        message.chat.id,
        WELCOME_MESSAGE,
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):

    if call.data == "buy":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "🛒 Welcome to our subscription store!\n\n"
            "Available plans will be displayed here soon."
        )

    elif call.data == "demo":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "📺 DEMO\n\n"
            "Our demo information will be available here soon."
        )

    elif call.data == "plan":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "🔎 MY PLAN\n\n"
            "No active subscription found."
        )

    elif call.data == "support":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "💬 CONTACT SUPPORT\n\n"
            "Please contact our support team for assistance."
        )

    else:
        bot.answer_callback_query(call.id, "Invalid option")

print("VIP STORE BOT IS RUNNING!")

bot.infinity_polling(skip_pending=True)

