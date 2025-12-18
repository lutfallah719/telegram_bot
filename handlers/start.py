from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext
from database import add_user

def start_command(update: Update, context: CallbackContext):
    user = update.effective_user
    add_user(user.id, user.username)
    
    keyboard = [
        [InlineKeyboardButton("حسابي", callback_data="account")],
        [InlineKeyboardButton("الإعدادات", callback_data="settings")],
        [InlineKeyboardButton("مساعدة", callback_data="help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    update.message.reply_text(
        f"مرحباً {user.first_name}! 👋\nاختر أحد الخيارات:", 
        reply_markup=reply_markup
    )
