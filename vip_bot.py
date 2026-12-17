
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)

# ORIGINAL WELCOME MESSAGE - UNCHANGED
WELCOME_MESSAGE = """
🔥 WELCOME TO VIP STORE 🔥

Welcome! We're glad to have you here.

✨ Explore our subscription plans.
🎯 Check out the demo.
⚡ Get support whenever you need assistance.

👇 Select an option below:
"""

# VIP SUBSCRIPTION MESSAGE
VIP_MESSAGE = """
⚡ Vip
━━━━━━━━━━━━━━━━━━━━━━━

🔒 Choose your Vip plan and step into exclusive content ✔️

💎 1 Month — ₹199
💎 3 Months — ₹499 (₹166/m 16%) cheaper
💎 12 Months — ₹999 (₹83/m 58%) cheaper

💎 Access our premium video collection
⚡️ Instant activation after purchase
🔒 Upgrade now and enjoy a true Vip experience.
"""

# MAIN MENU
def main_menu():
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("🛒 Buy Now (UPI)", callback_data="buy"),
        InlineKeyboardButton("📺 DEMO", callback_data="demo"),
        InlineKeyboardButton("🔎 My Plan", callback_data="plan"),
        InlineKeyboardButton("💬 Contact Support", callback_data="support")
    )
    return keyboard

# VIP PLANS MENU
def vip_menu():
    keyboard = InlineKeyboardMarkup(row_width=1)

    keyboard.add(
        InlineKeyboardButton(
            "🎁 Monthly (30 days) ₹199",
            callback_data="monthly"
        ),
        InlineKeyboardButton(
            "🎁 3 Monthly (90 days) ₹499",
            callback_data="three_months"
        ),
        InlineKeyboardButton(
            "🎁 1 Yearly (365 days) ₹999",
            callback_data="yearly"
        ),
        InlineKeyboardButton(
            "⬅️ Back",
            callback_data="back"
        )
    )
    return keyboard

# START COMMAND
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        WELCOME_MESSAGE,
        reply_markup=main_menu()
    )

# BUTTON HANDLERS
@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):

    chat_id = call.message.chat.id
    message_id = call.message.message_id

    if call.data == "buy":
        bot.answer_callback_query(call.id)

        bot.edit_message_text(
            VIP_MESSAGE,
            chat_id,
            message_id,
            reply_markup=vip_menu()
        )

    elif call.data == "back":
        bot.answer_callback_query(call.id)

        bot.edit_message_text(
            WELCOME_MESSAGE,
            chat_id,
            message_id,
            reply_markup=main_menu()
        )

    elif call.data in ["monthly", "three_months", "yearly"]:

        bot.answer_callback_query(call.id)

        plans = {
            "monthly": ("Monthly", 199, 30),
            "three_months": ("3 Monthly", 499, 90),
            "yearly": ("1 Yearly", 999, 365)
        }

        name, price, days = plans[call.data]

        bot.send_message(
            chat_id,
            f"🎁 Selected Plan: {name}\n"
            f"💰 Price: ₹{price}\n"
            f"📅 Duration: {days} days\n\n"
            "💳 Payment setup coming soon!"
        )

    elif call.data == "demo":
        bot.answer_callback_query(call.id)
        bot.send_message(
            chat_id,
            "📺 DEMO\n\nDemo information coming soon."
        )

    elif call.data == "plan":
        bot.answer_callback_query(call.id)
        bot.send_message(
            chat_id,
            "🔎 MY PLAN\n\nNo active subscription found."
        )

    elif call.data == "support":
        bot.answer_callback_query(call.id)
        bot.send_message(
            chat_id,
            "💬 CONTACT SUPPORT\n\nContact our support team."
        )

    else:
        bot.answer_callback_query(call.id, "Invalid option")


print("🔥 VIP STORE BOT IS RUNNING!")

bot.infinity_polling(skip_pending=True)
