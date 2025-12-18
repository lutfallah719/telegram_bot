from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext

def settings_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    keyboard = [
        [InlineKeyboardButton("تغيير اللغة", callback_data="change_lang")],
        [InlineKeyboardButton("تفعيل الإشعارات", callback_data="toggle_notify")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    query.answer()
    query.edit_message_text("⚙️ إعدادات البوت:", reply_markup=reply_markup)
