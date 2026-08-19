from flask import Flask
from threading import Thread
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os
import asyncio

# === CONFIG ===
TOKEN = os.getenv("TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
YOUR_CHANNEL_TAG = "@Stock_Results_News_Express"


async def clean_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if not message:
        return

    # Handle TEXT messages
    if message.text:
        text = message.text
        unwanted = [
            "@Beatthestreetnews", "@BeatTheStreetNews",
            "[t.me/Beatthestreetnews](http://t.me/Beatthestreetnews)",
            "[t.me/BeatTheStreetNews](http://t.me/BeatTheStreetNews)"
        ]
        for tag in unwanted:
            text = text.replace(tag, "")
        text = text.strip() + f"\n\n{YOUR_CHANNEL_TAG}"

        await context.bot.send_message(
            chat_id=CHANNEL_ID,
            text=text,
            disable_web_page_preview=True
        )

    # Handle PHOTOS
    elif message.photo:
        caption = message.caption or ""
        for tag in [
            "@Beatthestreetnews", "@BeatTheStreetNews",
            "[t.me/Beatthestreetnews](http://t.me/Beatthestreetnews)",
            "[t.me/BeatTheStreetNews](http://t.me/BeatTheStreetNews)"
        ]:
            caption = caption.replace(tag, "")
        caption = caption.strip() + f"\n\n{YOUR_CHANNEL_TAG}"

        await context.bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=message.photo[-1].file_id,
            caption=caption
        )

    # Handle VIDEOS
    elif message.video:
        caption = message.caption or ""
        for tag in [
            "@Beatthestreetnews", "@BeatTheStreetNews",
            "[t.me/Beatthestreetnews](http://t.me/Beatthestreetnews)",
            "[t.me/BeatTheStreetNews](http://t.me/BeatTheStreetNews)"
        ]:
            caption = caption.replace(tag, "")
        caption = caption.strip() + f"\n\n{YOUR_CHANNEL_TAG}"

        await context.bot.send_video(
            chat_id=CHANNEL_ID,
            video=message.video.file_id,
            caption=caption
        )

    await message.reply_text("✅ Cleaned & posted to channel (not forwarded).")


# === TELEGRAM BOT SETUP ===
def run_bot():
    asyncio.set_event_loop(asyncio.new_event_loop())
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, clean_post))
    print("🤖 Bot is live — forward any post (text, photo, or video), and it'll repost cleanly with your tag!")
    app.run_polling()


# === KEEP-ALIVE SERVER (for Replit) ===
flask_app = Flask(__name__)

@flask_app.route('/')
def home():
    return "✅ Bot is alive!"

def run_flask():
    flask_app.run(host='0.0.0.0', port=8080)

# === RUN BOTH THREADS ===
if __name__ == "__main__":
    Thread(target=run_flask, daemon=True).start()
    run_bot()
