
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

VIP_MESSAGE = """
⚡ <b>VIP</b>
━━━━━━━━━━━━━━━━━━━━━━━

🔒 Choose your VIP plan and step into exclusive content ✔️

💎 1 Month — ₹199
💎 3 Months — ₹499 (₹166/m, 16% cheaper)
💎 12 Months — ₹999 (₹83/m, 58% cheaper)

💎 Access our premium video collection
⚡️ Instant activation after purchase
🔒 Upgrade now and enjoy a true VIP experience.
"""

PLANS = {
    "monthly": {
        "name": "Monthly (30 days)",
        "price": 199
    },
    "three_months": {
        "name": "3 Monthly (90 days)",
        "price": 499
    },
    "yearly": {
        "name": "1 Yearly (365 days)",
        "price": 999
    }
}


@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton(
            "🛒 Buy Now (UPI)", callback_data="buy"
        ),
        InlineKeyboardButton(
            "📺 DEMO", callback_data="demo"
        ),
        InlineKeyboardButton(
            "🔎 My Plan", callback_data="plan"
        ),
        InlineKeyboardButton(
            "💬 Contact Support", callback_data="support"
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
            )
        )

        bot.send_message(
            call.message.chat.id,
            VIP_MESSAGE,
            reply_markup=keyboard,
            parse_mode="HTML"
        )

    elif call.data in PLANS:
        bot.answer_callback_query(call.id)

        plan = PLANS[call.data]

        bot.send_message(
            call.message.chat.id,
            f"✅ You selected: {plan['name']}\n"
            f"💰 Amount: ₹{plan['price']}\n\n"
            "Payment setup is coming next!"
        )

    elif call.data == "demo":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "📺 DEMO\n\nDemo information will be available soon."
        )

    elif call.data == "plan":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "🔎 MY PLAN\n\nNo active subscription found."
        )

    elif call.data == "support":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "💬 CONTACT SUPPORT\n\nPlease contact our support team."
        )

    else:
        bot.answer_callback_query(call.id, "Invalid option")


print("🔥 VIP STORE BOT IS RUNNING!")

bot.infinity_polling(skip_pending=True)
