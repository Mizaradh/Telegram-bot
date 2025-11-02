from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8397447978:AAHJG_5TxxdQuIO_JIMOliAi3igzT-8TgSo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # رابط صفحة الويب الخاصة بك (التي سننشئها في المرحلة التالية)
    web_app_url = "https://example.com/app"  

    keyboard = [
        [InlineKeyboardButton("🚀 START EARN", web_app=WebAppInfo(url=web_app_url))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Welcome to your currency bot 💰\n Click the button below to start earning every 12 hours:",
        reply_markup=reply_markup
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()