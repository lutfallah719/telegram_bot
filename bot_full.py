from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CallbackQueryHandler, CommandHandler, ContextTypes

TOKEN = "8007643221:AAGLzjjQ59OTJcRSS5Ni1fmDr-pBnOHPp0U"

# --- دوال الأزرار ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("حسابي", callback_data="account"),
         InlineKeyboardButton("الإعدادات", callback_data="settings")],
        [InlineKeyboardButton("مساعدة", callback_data="help"),
         InlineKeyboardButton("عن البوت", callback_data="about")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("مرحباً! اختر أحد الخيارات:", reply_markup=reply_markup)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()  # لا يظهر للمستخدم، فقط لتأكيد الضغط
    data = query.data

    if data == "account":
        # مثال: عرض معلومات المستخدم
        await query.edit_message_text("👤 حسابك:\nاسم المستخدم: {}\nنقاطك: 120".format(query.from_user.username))
    elif data == "settings":
        await query.edit_message_text("⚙️ إعدادات البوت:\n1. تغيير اللغة\n2. تعديل الإشعارات")
    elif data == "help":
        await query.edit_message_text("❓ مساعدة:\n- استخدم الأزرار للتنقل\n- /start لإعادة القائمة الرئيسية")
    elif data == "about":
        await query.edit_message_text("🤖 هذا بوت تجريبي احترافي من تطوير لُطف الله")

# --- تهيئة التطبيق ---
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_callback))

# --- تشغيل البوت ---
print("✅ البوت جاهز! أرسل /start في تيليجرام")
app.run_polling()
