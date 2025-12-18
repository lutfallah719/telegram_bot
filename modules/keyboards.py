from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def main_menu():
    keyboard = [
        [InlineKeyboardButton("حسابي", callback_data="account")],
        [InlineKeyboardButton("الإعدادات", callback_data="settings")],
        [InlineKeyboardButton("مساعدة", callback_data="help")]
    ]
    return InlineKeyboardMarkup(keyboard)
