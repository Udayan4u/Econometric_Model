"""
bot.py
------
Telegram bot utilities.
Provides the core send functions used by main.py.

Your original send_telegram_message() is preserved below for backward
compatibility. main.py uses the async versions directly via the
Application object, so this file primarily holds credentials and
any custom send logic you want to reuse.
"""

from dotenv import load_dotenv
import os
import asyncio
import telegram

load_dotenv()

# ── Credentials (loaded from .env) ────────────────────────────────────────────
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID   = os.getenv("TELEGRAM_CHAT_ID")

# ── Bot instance (for standalone use) ────────────────────────────────────────
bot = telegram.Bot(token=BOT_TOKEN)


# ── Your original function — preserved exactly ────────────────────────────────
def send_telegram_message(message_text: str):
    """
    Original synchronous send function.
    NOTE: python-telegram-bot v20+ is async internally.
    This wrapper handles the event loop automatically.
    """
    async def _send():
        async with telegram.Bot(token=BOT_TOKEN) as b:
            await b.send_message(chat_id=CHAT_ID, text=message_text)

    try:
        asyncio.run(_send())
        print(f"Message sent successfully to chat ID: {CHAT_ID}")
    except Exception as e:
        print(f"Error sending message: {e}")


# ── Async version (used by main.py) ───────────────────────────────────────────
async def send_message_async(text: str, parse_mode: str = "Markdown"):
    """
    Async send — called directly by main.py when no Application
    object is available (e.g. quick notifications, error alerts).
    """
    try:
        async with telegram.Bot(token=BOT_TOKEN) as b:
            await b.send_message(
                chat_id=CHAT_ID,
                text=text,
                parse_mode=parse_mode
            )
    except Exception as e:
        print(f"Error sending async message: {e}")


# ── Quick test ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Testing bot.py...")
    send_telegram_message("✅ AutoApply bot.py test — connection successful!")
    print("Done. Check your Telegram channel.")