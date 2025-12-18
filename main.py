import os
import asyncio
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)
from dotenv import load_dotenv
from modules.keyboards import main_menu

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# === Handlers ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً! اختر خيار من القائمة أدناه ⬇️",
        reply_markup=main_menu()
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "account":
        await query.edit_message_text("🔹 هنا حسابك")
    elif query.data == "settings":
        await query.edit_message_text("⚙️ هنا إعدادات البوت")
    elif query.data == "help":
        await query.edit_message_text("❓ هنا المساعدة")

# مهمة يومية مثال
async def daily_notifications(app):
    while True:
        print("إرسال إشعارات يومية...")
        await asyncio.sleep(86400)  # كل 24 ساعة

# دالة post-init لتشغيل المهام بعد تشغيل البوت
async def on_startup(app):
    app.create_task(daily_notifications(app))

# === Main ===
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    # تشغيل المهام بعد بدء التطبيق
    app.post_init = on_startup

    print("✅ البوت يعمل الآن — أرسل /start في تيليجرام")
    app.run_polling()  # لا تستخدم asyncio.run()

if __name__ == "__main__":
    main()
