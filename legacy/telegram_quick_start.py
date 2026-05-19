"""
TELEGRAM AUTO MESSAGE SENDER - QUICK START VERSION
Easy to use, just add your groups and run!
"""

import asyncio
import logging
from telethon import TelegramClient
from telethon.errors import FloodWaitError, ChatAdminRequiredError, UserBannedInChannelError

# ═════════════════════════════════════════════════════════════
# 🔴 EDIT THESE 3 THINGS ONLY:
# ═════════════════════════════════════════════════════════════

# 1. Your Telegram API credentials (from https://my.telegram.org)
API_ID = "YOUR_API_ID"
API_HASH = "YOUR_API_HASH"
PHONE = "+91XXXXXXXXXX"

# 2. Add your groups here (group usernames)
GROUPS = [
    # Example: "my_group_1", "another_group", "@channel_name"
    # Add your groups below:
]

# 3. Your custom message (already formatted beautifully!)
MESSAGE = """⚙️ PREMIUM METHODS ⚙️

🎬 YOUTUBE PREMIUM METHOD - 30 RS
🎵 SPOTIFY PREMIUM METHOD - 30 RS
💬 CHATGPT PREMIUM METHOD - 30 RS
🤖 GOOGLE GEMINI PREMIUM METHOD - 30 RS
📦 AMAZON PRIME METHOD - 30 RS
🎥 PRIME VIDEO PREMIUM METHOD - 30 RS
🍌 CRUNCHYROLL PREMIUM METHOD - 30 RS
🎮 PLAYSTORE VERIFICATION CARD METHOD - 20 RS
📚 ANY PAID COURSE FROM SITE METHOD - 20 RS
🎨 CANVA PREMIUM METHOD - 20 RS
🚫 WHATSAPP PERMANENT BAN METHOD - 30 RS
✅ WHATSAPP UNBAN METHOD - 30 RS
🛍️ SHEIN CODE COUPON METHOD + FREE BOT - 30 RS
💳 AMAZON REFUND METHOD - 100 RS
📱 FLIPKART REFUND METHOD - 80 RS
⚡ BLINKIT REFUND METHOD - 70 RS
🚀 ZEPTO REFUND METHOD - 70 RS

━━━━━━━━━━━━━━━━━━━━━━━━

💰 REFUNDZ TRICKS FOR SELL ✅
📌 Zeptö
📌 Blin.kìt
📌 Meeshó
📌 Myntrá
📌 Swíggy
📌 Zømatø
📌 Amazön Giftcàrd

⚡️ FAST & EASY REFUNDS
🔒 100% SECURE PROCESS

━━━━━━━━━━━━━━━━━━━━━━━━

#REFUND_APPS:
• Blinkit • Swiggy • Zömato • Amazön
• Instamart • Zepto • Flipkart • FK Minutes
• Big Basket • Hyugalife • Jiomart • BigBasket

✅ GET REFUND WITHOUT RETURNING PRODUCT

💥 ESCROW/PAY AFTER REFUND
🌈 100% SAFE & PROVEN METHOD

💬 DM @Pikachuu_01x

════════════════════════
✉️ ALL PAYMENTS ACCEPTED
   🔹 UPI 🔹 GIFTCARD 🔹 REDEEM CODE
════════════════════════

📞 CONTACT FOR INSTANT HELP
20% CUT AFTER CONFIRMED REFUND ✅"""

# ═════════════════════════════════════════════════════════════
# ⏱️ TIMING (increase these for safer operation)
# ═════════════════════════════════════════════════════════════

DELAY_BETWEEN_GROUPS = 20  # Wait 20 seconds between each group
MAX_RETRIES = 2

# ═════════════════════════════════════════════════════════════
# ⚙️ DO NOT EDIT BELOW THIS LINE
# ═════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('telegram_sender.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class QuickSender:
    def __init__(self, api_id, api_hash, phone):
        self.api_id = api_id
        self.api_hash = api_hash
        self.phone = phone
        self.client = None
        self.success = 0
        self.failed = 0
        self.skipped = 0

    async def start(self):
        try:
            self.client = TelegramClient('quick_session', self.api_id, self.api_hash)
            await self.client.start(phone=self.phone)
            logger.info("✅ Connected to Telegram")
            return True
        except Exception as e:
            logger.error(f"❌ Connection error: {e}")
            return False

    async def send(self, group, msg, retry=0):
        try:
            logger.info(f"📤 Sending to: {group}")
            await self.client.send_message(group, msg)
            logger.info(f"✅ Success: {group}")
            self.success += 1
            return True
        except FloodWaitError as e:
            logger.warning(f"⏳ Rate limited. Waiting {e.seconds}s...")
            await asyncio.sleep(e.seconds + 5)
            if retry < MAX_RETRIES:
                return await self.send(group, msg, retry + 1)
            self.failed += 1
        except ChatAdminRequiredError:
            logger.warning(f"⚠️ Need admin rights in {group}")
            self.skipped += 1
        except UserBannedInChannelError:
            logger.warning(f"⚠️ Banned from {group}")
            self.skipped += 1
        except Exception as e:
            logger.error(f"❌ Error in {group}: {str(e)}")
            if retry < MAX_RETRIES:
                await asyncio.sleep(5)
                return await self.send(group, msg, retry + 1)
            self.failed += 1
        return False

    async def send_all(self, groups, message):
        if not groups:
            logger.error("❌ No groups added! Edit GROUPS list above.")
            return

        logger.info(f"🚀 Starting send to {len(groups)} groups")
        for i, group in enumerate(groups, 1):
            await self.send(group, message)
            if i < len(groups):
                logger.info(f"⏳ Waiting {DELAY_BETWEEN_GROUPS}s before next...")
                await asyncio.sleep(DELAY_BETWEEN_GROUPS)

        self.show_summary()

    def show_summary(self):
        logger.info("\n" + "="*50)
        logger.info("📊 SUMMARY")
        logger.info("="*50)
        logger.info(f"✅ Success: {self.success}")
        logger.info(f"❌ Failed: {self.failed}")
        logger.info(f"⚠️ Skipped: {self.skipped}")
        logger.info(f"📊 Total: {self.success + self.failed + self.skipped}")
        logger.info("="*50)

    async def stop(self):
        if self.client:
            await self.client.disconnect()
            logger.info("🛑 Disconnected")


async def main():
    sender = QuickSender(API_ID, API_HASH, PHONE)
    if await sender.start():
        await sender.send_all(GROUPS, MESSAGE)
    await sender.stop()


if __name__ == "__main__":
    asyncio.run(main())
