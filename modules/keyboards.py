from telebot import types

def main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("حسابي", "الإعدادات", "مساعدة")
    return keyboard
