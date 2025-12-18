import os
from telebot import TeleBot
from modules.handlers import register_handlers

TOKEN = os.getenv("BOT_TOKEN") or "8007643221:AAGLzjjQ59OTJcRSS5Ni1fmDr-pBnOHPp0U"
bot = TeleBot(TOKEN)

register_handlers(bot)

print("✅ البوت بدأ العمل! أرسل /start في تيليجرام")
bot.infinity_polling()
