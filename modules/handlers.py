from telebot import types
from modules.keyboards import main_keyboard
from modules.database import get_user_info, init_db

init_db()

def register_handlers(bot):
    @bot.message_handler(commands=["start"])
    def start(message):
        user_info = get_user_info(message.from_user.id)
        if not user_info:
            bot.send_message(message.chat.id, "مرحبًا بك! لقد تم تسجيلك في قاعدة البيانات.")
        else:
            bot.send_message(message.chat.id, f"مرحبًا {message.from_user.first_name}!")
        bot.send_message(message.chat.id, "اختر خيارًا من الأزرار:", reply_markup=main_keyboard())

    @bot.message_handler(func=lambda msg: msg.text == "حسابي")
    def my_account(message):
        user_info = get_user_info(message.from_user.id)
        if user_info:
            bot.send_message(message.chat.id, f"📌 معلوماتك:\nاسم المستخدم: {message.from_user.username}\nID: {message.from_user.id}")
        else:
            bot.send_message(message.chat.id, "لم يتم العثور على معلوماتك في قاعدة البيانات.")

    @bot.message_handler(func=lambda msg: msg.text == "الإعدادات")
    def settings(message):
        bot.send_message(message.chat.id, "⚙️ إعدادات البوت:\n- اللغة: العربية\n- الإشعارات: مفعلة")

    @bot.message_handler(func=lambda msg: msg.text == "مساعدة")
    def help(message):
        bot.send_message(message.chat.id, "❓ دليل الاستخدام:\n1. /start - لبدء البوت\n2. حسابي - عرض معلوماتك\n3. الإعدادات - تعديل إعداداتك\n4. مساعدة - دليل البوت")
