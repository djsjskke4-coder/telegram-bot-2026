import os
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, filters, ContextTypes
from groq import Groq
from gtts import gTTS

# جلب المفاتيح من إعدادات Koyeb
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

# رابط حسابك الشخصي (قم بتعديله إذا أردت)
MY_TELEGRAM_LINK = "https://t.me/djsjskke4" 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_msg = (
        f"مرحباً! أنا بوت ذكاء اصطناعي متطور. ✨\n\n"
        f"تم تطويري بواسطة المبدع: **إسحاق** (Ishak).\n"
        f"يمكنك التواصل مع مطوري هنا: {MY_TELEGRAM_LINK}"
    )
    await update.message.reply_text(welcome_msg, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    user_id = update.message.from_user.id

    # 1. ميزة التعرف على المطور
    if any(word in user_text for word in ["من صنعك", "مطورك", "مين عملك"]):
        await update.message.reply_text(f"م مطوري هو إسحاق (Ishak) 👑\nرابط حسابه: {MY_TELEGRAM_LINK}")
        return

    # 2. ميزة إنشاء الصور (وهمية حالياً لأنها تحتاج اشتراك مدفوع، سنفعلها بالذكاء الاصطناعي النصي)
    if user_text.startswith(("ارسم", "صورة")):
        await update.message.reply_text("جاري تخيل الصورة وإنشائها لك... 🎨")
        # هنا نضع كود توليد الصور (مثلاً عبر API خارجي لاحقاً)
        await update.message.reply_text("ميزة الصور قيد التفعيل النهائي على سيرفرات Koyeb!")
        return

    # 3. معالجة النص عبر Groq
    try:
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": user_text}],
            model="llama3-70b-8192",
        )
        reply_text = chat_completion.choices[0].message.content
    except:
        reply_text = "عذراً، حدث ضغط على المحرك. حاول ثانية."

    await update.message.reply_text(reply_text)

    # 4. ميزة الرسائل الصوتية (عند الطلب فقط)
    voice_commands = ["تكلم", "قل", "انطق", "أسمعني", "صوت"]
    if any(cmd in user_text for cmd in voice_commands):
        try:
            tts = gTTS(text=reply_text, lang='ar')
            tts.save("voice.ogg")
            with open("voice.ogg", "rb") as audio:
                await update.message.reply_voice(voice=audio)
            os.remove("voice.ogg")
        except Exception as e:
            print(f"Error in TTS: {e}")

if __name__ == "__main__":
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("البوت يعمل الآن...")
    app.run_polling()
