
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)

# WELCOME MESSAGE
WELCOME_MESSAGE = """
👑 WELCOME TO VIP STORE 👑

━━━━━━━━━━━━━━━━━━

🔥 Welcome to our official VIP platform!

✨ Explore our available membership plans.
🎁 Check our demo information.
💎 Manage your subscription easily.

━━━━━━━━━━━━━━━━━━

⚡ FAST SUPPORT
🔐 Secure access
📲 Easy membership management

👇 SELECT AN OPTION BELOW
"""

# MAIN MENU
def main_menu():
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("🛒 Buy Now (UPI)", callback_data="buy"),
        InlineKeyboardButton("🎁 DEMO", callback_data="demo")
    )

    keyboard.add(
        InlineKeyboardButton("🔎 My Plan", callback_data="plan"),
        InlineKeyboardButton("💬 Contact Support ", callback_data="support")
    )

    return keyboard


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        WELCOME_MESSAGE,
        reply_markup=main_menu()
    )


@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):

    if call.data == "buy":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "💎 MEMBERSHIP PLANS\n\n"
            "Choose your preferred membership:\n\n"
            "🗓 365 DAYS\n"
            "♾ LIFETIME\n\n"
            "Payment options will be available here."
        )

    elif call.data == "demo":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "🎁 DEMO SECTION\n\n"
            "View our authorized sample and "
            "membership information here."
        )

    elif call.data == "plan":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "👤 MY MEMBERSHIP\n\n"
            "No active membership found."
        )

    elif call.data == "support":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "💬 CUSTOMER SUPPORT\n\n"
            "Please contact our official support team."
        )

    elif call.data == "updates":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "📢 Welcome to VIP STORE updates!"
        )


print("VIP STORE BOT IS RUNNING...")
bot.infinity_polling()

