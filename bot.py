import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    kb = InlineKeyboardMarkup()
    kb.add(
        InlineKeyboardButton("🛍️ Products", callback_data="products")
    )
    kb.add(
        InlineKeyboardButton(
            "👑 Admin",
            url="https://t.me/rakib_root69bot"
        )
    )

    bot.send_message(
        message.chat.id,
        "🌟 স্বাগতম!\n\nনিচের মেনু থেকে একটি অপশন নির্বাচন করুন:",
        reply_markup=kb
    )


@bot.callback_query_handler(func=lambda call: call.data == "products")
def products(call):
    bot.answer_callback_query(call.id)

    text = """🛍️ DIGITAL PRODUCTS

💳 AIM HACK 
▪️ 1 hour — 30৳
▪️ 3 hour — 80৳
▪️ 7 hour — 150৳

💳 BALA MODE
▪️ 1 hour — 40৳
▪️ 3 hour — 100৳
▪️ 7 hour — 180৳

💸 PAYMENT
▪️ bKash
▪️ Nagad

👑 SELLER: rakib_root69

📩 Order করতে Admin-এর সাথে যোগাযোগ করুন।
"""

    bot.send_message(
        call.message.chat.id,
        text
    )


bot.infinity_polling()
