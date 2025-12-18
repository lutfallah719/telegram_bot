from telegram import Update
from telegram.ext import CallbackContext

def help_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    query.edit_message_text(
        "❓ المساعدة:\n- استخدم /start لعرض القوائم\n- اختر أي زر لمعرفة وظائفه\n- لمزيد من الدعم، تواصل معنا"
    )
