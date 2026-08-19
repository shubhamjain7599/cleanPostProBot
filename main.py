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

    # === UNWANTED TAGS ===
    unwanted = [
        "@Beatthestreetnews",
        "@BeatTheStreetNews",
        "[t.me/Beatthestreetnews](http://t.me/Beatthestreetnews)",
        "[t.me/BeatTheStreetNews](http://t.me/BeatTheStreetNews)"
    ]

    # === HANDLE TEXT MESSAGES ===
    if message.text:
        text = message.text

        for tag in unwanted:
            text = text.replace(tag, "")

        text = text.strip() + f"\n\n{YOUR_CHANNEL_TAG}"

        await context.bot.send_message(
            chat_id=CHANNEL_ID,
            text=text,
            disable_web_page_preview=True
        )

    # === HANDLE PHOTOS ===
    elif message.photo:
        caption = message.caption or ""

        for tag in unwanted:
            caption = caption.replace(tag, "")

        caption = caption.strip() + f"\n\n{YOUR_CHANNEL_TAG}"

        await context.bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=message.photo[-1].file_id,
            caption=caption
        )

    # === HANDLE VIDEOS ===
    elif message.video:
        caption = message.caption or ""

        for tag in unwanted:
            caption = caption.replace(tag, "")

        caption = caption.strip() + f"\n\n{YOUR_CHANNEL_TAG}"

        await context.bot.send_video(
            chat_id=CHANNEL_ID,
            video=message.video.file_id,
            caption=caption
        )

    # === CONFIRMATION ===
    await message.reply_text(
        "✅ Cleaned & posted to channel (not forwarded)."
    )


# ============================================================
# TELEGRAM BOT SETUP
# ============================================================

def run_bot():
    # Create a new event loop for the Telegram bot thread
    asyncio.set_event_loop(asyncio.new_event_loop())

    app = ApplicationBuilder().token(TOKEN).build()

    # Handle all non-command messages
    app.add_handler(
        MessageHandler(
            filters.ALL & ~filters.COMMAND,
            clean_post
        )
    )

    print(
        "🤖 Bot is live — forward any post "
        "(text, photo, or video), and it'll repost "
        "cleanly with your tag!"
    )

    # Start Telegram polling
    app.run_polling()


# ============================================================
# KOYEB WEB SERVER
# ============================================================

flask_app = Flask(__name__)


@flask_app.route("/")
def home():
    return "✅ CleanPostPro Bot is alive!"


@flask_app.route("/health")
def health():
    return "OK"


def run_flask():
    # Koyeb provides the PORT environment variable.
    # 8000 is used as a fallback for local testing.
    port = int(os.getenv("PORT", 8000))

    flask_app.run(
        host="0.0.0.0",
        port=port
    )


# ============================================================
# RUN BOTH SERVICES
# ============================================================

if __name__ == "__main__":

    # Start Flask web server in background
    Thread(
        target=run_flask,
        daemon=True
    ).start()

    # Start Telegram bot
    run_bot()
