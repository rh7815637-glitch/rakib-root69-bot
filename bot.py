import os
import json
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

DATA_FILE = "referrals.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

referrals = load_data()


@bot.message_handler(commands=["start"])
def start(message):
    user_id = str(message.from_user.id)
    args = message.text.split()

    if user_id not in referrals:
        referrals[user_id] = {
            "count": 0,
            "referred_by": None
        }

        if len(args) > 1:
            referrer = args[1]

            if referrer != user_id and referrer in referrals:
                referrals[referrer]["count"] += 1
                referrals[user_id]["referred_by"] = referrer

        save_data(referrals)

    kb = InlineKeyboardMarkup()

    kb.add(
        InlineKeyboardButton("🛍️ Products", callback_data="products")
    )

    kb.add(
        InlineKeyboardButton("👥 Refer", callback_data="refer"),
        InlineKeyboardButton("📊 My Referrals", callback_data="stats")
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

💳 Rezz x mods
▪️ 1 hour — 30৳
▪️ 3 hour — 80৳
▪️ 7 hour — 150৳

💳 Drip Wire
▪️ 1 hour — 40৳
▪️ 3 hour— 100৳
▪️ 12 hour — 180৳

💸 PAYMENT
▪️ bKash
▪️ Nagad

👑 SELLER: RAKIB

📩 Order করতে Admin-এর সাথে যোগাযোগ করুন।
"""

    bot.send_message(call.message.chat.id, text)


@bot.callback_query_handler(func=lambda call: call.data == "refer")
def refer(call):
    bot.answer_callback_query(call.id)

    user_id = call.from_user.id
    username = bot.get_me().username

    link = f"https://t.me/{username}?start={user_id}"

    bot.send_message(
        call.message.chat.id,
        f"👥 তোমার Referral Link:\n\n{link}\n\n"
        "এই লিংক বন্ধুদের পাঠাও।"
    )


@bot.callback_query_handler(func=lambda call: call.data == "stats")
def stats(call):
    bot.answer_callback_query(call.id)

    user_id = str(call.from_user.id)

    count = referrals.get(
        user_id,
        {"count": 0}
    )["count"]

    bot.send_message(
        call.message.chat.id,
        f"📊 তোমার Referral Statistics\n\n"
        f"👥 Total Referrals: {count}"
    )


bot.infinity_polling()
