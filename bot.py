from telegram.ext import Application, CommandHandler
import os

TOKEN = os.getenv("BOT_TOKEN")

async def start(update, context):
    await update.message.reply_text("🤖 Bot activo, salúdame")

async def ping(update, context):
    await update.message.reply_text("🏓 Pong")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ping", ping))

app.run_polling()
