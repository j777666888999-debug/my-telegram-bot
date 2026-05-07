from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8339607191:AAF1bKQ3eCzQfmohb_CPrmHAW4gHK_-5a1w"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom! Men oddiy botman 🤖")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "salom":
        await update.message.reply_text("Salom 👋")
    elif text == "alik":
        await update.message.reply_text("Alik 🤝")
    else:
        await update.message.reply_text("Men faqat salom va alikni tushunaman 🙂")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot ishlayapti...")
app.run_polling()
