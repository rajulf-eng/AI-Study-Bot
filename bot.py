import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# ======= Yahan apna Token aur API Key dalo =======
BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 Namaste! Main AI Study Bot hoon.\nMujhse koi bhi study question pucho."
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = update.message.text
    try:
        response = model.generate_content(question)
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("❌ Error: " + str(e))

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("🤖 AI Study Bot chal raha hai...")
app.run_polling()