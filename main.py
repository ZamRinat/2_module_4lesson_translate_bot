import telebot
from config import TOKEN

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🎄 Привет! С наступающим Новым годом! 🎅\n"
        "Отправь мне текст — я переведу его и сохраню историю. "
        "Пусть год будет добрым и волшебным! ❄️✨",
    )


bot.infinity_polling()
