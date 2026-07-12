import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "YOUR_BOT_TOKEN_HERE"   # غيّر هذا

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("مرحبا! استخدم /search username")

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("مثال: /search ahmed123")
        return
    
    username = context.args[0].strip('@')
    await update.message.reply_text(f"جاري البحث عن @{username}...\n(حالياً البحث بسيط)")
    
    # معلومات أساسية
    user = update.effective_user
    text = f"**نتائج البحث**\n\n"
    text += f"الاسم: {user.full_name}\n"
    text += f"يوزرنيم: @{user.username or 'غير موجود'}\n"
    text += f"ID: {user.id}\n\n"
    text += "🔍 البحث المتقدم (Sherlock) غير مفعل حالياً على الاستضافة."
    
    await update.message.reply_text(text, parse_mode='Markdown')

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("search", search))
    print("البوت يعمل...")
    app.run_polling()