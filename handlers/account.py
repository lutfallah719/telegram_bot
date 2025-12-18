from telegram import Update
from telegram.ext import CallbackContext
from database import get_user

def account_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    user_data = get_user(query.from_user.id)
    points = user_data[2] if user_data else 0
    query.answer()
    query.edit_message_text(f"🧾 حسابك:\n- معرفك: {query.from_user.username}\n- نقاطك: {points}")
