import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from googletrans import Translator

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# Translator
translator = Translator()

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 မင်္ဂလာပါ!\n"
        "မြန်မာ/တရုတ်/အင်္ဂလိပ် စာပေးလိုက်ပါ\n"
        "သင့်ဘာသာကို စိစစ်ပြီး နှစ်ဘာသာတူထွက်ပေးမယ်။"
    )

# Message handler
async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    try:
        # detect language
        detected = translator.detect(text).lang

        if detected == "my":  # မြန်မာ
            result_cn = translator.translate(text, src="my", dest="zh-cn").text
            result_en = translator.translate(text, src="my", dest="en").text
            response = f"🇨🇳 Chinese: {result_cn}\n\n🇬🇧 English: {result_en}"

        elif detected in ["zh-cn", "zh-tw"]:  # တရုတ်
            result_my = translator.translate(text, src="zh-cn", dest="my").text
            result_en = translator.translate(text, src="zh-cn", dest="en").text
            response = f"🇲🇲 Myanmar: {result_my}\n\n🇬🇧 English: {result_en}"

        elif detected == "en":  # အင်္ဂလိပ်
            result_my = translator.translate(text, src="en", dest="my").text
            result_cn = translator.translate(text, src="en", dest="zh-cn").text
            response = f"🇲🇲 Myanmar: {result_my}\n\n🇨🇳 Chinese: {result_cn}"

        else:
            response = "🤖 မထောက်ပံ့ထားသေးတဲ့ဘာသာပါ။"

        await update.message.reply_text(response)

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

def main():
    TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"  # <- BotFather က ယူထားတဲ့ Token ထည့်ပါ
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate))

    app.run_polling()

if __name__ == "__main__":
    main()
