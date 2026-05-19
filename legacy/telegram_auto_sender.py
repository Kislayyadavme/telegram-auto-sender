"""
Telegram Auto Message Sender
- Safe and undetectable
- Delays between messages to avoid rate limiting
- Custom message support with symbols
- Error handling and logging
"""

import asyncio
import logging
from datetime import datetime
from telethon import TelegramClient
from telethon.errors import (
    FloodWaitError,
    ChatAdminRequiredError,
    UserBannedInChannelError,
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('telegram_sender.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Telegram API Credentials (Get from https://my.telegram.org)
API_ID = "YOUR_API_ID"  # Replace with your API ID
API_HASH = "YOUR_API_HASH"  # Replace with your API Hash
PHONE_NUMBER = "YOUR_PHONE_NUMBER"  # Replace with your phone number

# Custom Message with Symbols
CUSTOM_MESSAGE = """⚙️ PREMIUM METHODS ⚙️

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

# List of telegram groups (can be group username or ID)
TELEGRAM_GROUPS = [
    # Add your group usernames or IDs here
    # Example: "group_name_1", "group_name_2", "@group_username"
    # "group1",
    # "group2",
    # "@channel_name",
]

# Timing Configuration (in seconds)
DELAY_BETWEEN_GROUPS = 15  # Wait 15 seconds between sending to different groups
DELAY_BETWEEN_ATTEMPTS = 5  # Wait 5 seconds before retrying failed group
MAX_RETRIES = 3  # Maximum retry attempts per group


class TelegramAutoSender:
    def __init__(self, api_id, api_hash, phone_number):
        self.api_id = api_id
        self.api_hash = api_hash
        self.phone_number = phone_number
        self.client = None
        self.success_count = 0
        self.failed_count = 0
        self.skipped_count = 0

    async def start_client(self):
        """Initialize and start the Telegram client"""
        try:
            self.client = TelegramClient('session_name', self.api_id, self.api_hash)
            await self.client.start(phone=self.phone_number)
            logger.info("✅ Telegram client started successfully")
            return True
        except Exception as e:
            logger.error(f"❌ Error starting client: {e}")
            return False

    async def send_message_to_group(self, group, message, retry_count=0):
        """Send message to a specific group with error handling"""
        try:
            logger.info(f"📤 Sending message to: {group}")
            
            # Send message
            await self.client.send_message(group, message)
            
            logger.info(f"✅ Message sent successfully to: {group}")
            self.success_count += 1
            return True

        except FloodWaitError as e:
            logger.warning(f"⏳ Flood wait error for {group}. Waiting {e.seconds} seconds...")
            await asyncio.sleep(e.seconds + 5)
            
            # Retry after flood wait
            if retry_count < MAX_RETRIES:
                return await self.send_message_to_group(group, message, retry_count + 1)
            else:
                logger.error(f"❌ Max retries reached for {group}")
                self.failed_count += 1
                return False

        except ChatAdminRequiredError:
            logger.warning(f"⚠️ Admin rights required for {group} - Skipping")
            self.skipped_count += 1
            return False

        except UserBannedInChannelError:
            logger.warning(f"⚠️ You are banned from {group} - Skipping")
            self.skipped_count += 1
            return False

        except Exception as e:
            logger.error(f"❌ Error sending to {group}: {str(e)}")
            
            if retry_count < MAX_RETRIES:
                logger.info(f"🔄 Retrying {group} (Attempt {retry_count + 1}/{MAX_RETRIES})")
                await asyncio.sleep(DELAY_BETWEEN_ATTEMPTS)
                return await self.send_message_to_group(group, message, retry_count + 1)
            else:
                self.failed_count += 1
                return False

    async def send_to_all_groups(self, groups, message):
        """Send message to all groups with delays"""
        if not groups:
            logger.error("❌ No groups configured!")
            return

        logger.info(f"🚀 Starting to send messages to {len(groups)} groups")
        logger.info(f"⏱️ Delay between groups: {DELAY_BETWEEN_GROUPS} seconds")

        for index, group in enumerate(groups, 1):
            logger.info(f"\n📍 Group {index}/{len(groups)}: {group}")
            
            # Send message
            await self.send_message_to_group(group, message)
            
            # Delay before next group (except for last group)
            if index < len(groups):
                logger.info(f"⏳ Waiting {DELAY_BETWEEN_GROUPS} seconds before next group...")
                await asyncio.sleep(DELAY_BETWEEN_GROUPS)

    async def print_summary(self):
        """Print summary of sending results"""
        total = self.success_count + self.failed_count + self.skipped_count
        logger.info("\n" + "="*50)
        logger.info("📊 SENDING SUMMARY")
        logger.info("="*50)
        logger.info(f"✅ Success: {self.success_count}")
        logger.info(f"❌ Failed: {self.failed_count}")
        logger.info(f"⚠️ Skipped: {self.skipped_count}")
        logger.info(f"📊 Total: {total}")
        logger.info("="*50 + "\n")

    async def stop_client(self):
        """Stop the Telegram client"""
        if self.client:
            await self.client.disconnect()
            logger.info("🛑 Client disconnected")


async def main():
    """Main function"""
    sender = TelegramAutoSender(API_ID, API_HASH, PHONE_NUMBER)
    
    # Start client
    if not await sender.start_client():
        logger.error("Failed to start client")
        return
    
    try:
        # Send messages to all groups
        await sender.send_to_all_groups(TELEGRAM_GROUPS, CUSTOM_MESSAGE)
        
        # Print summary
        await sender.print_summary()
        
    except KeyboardInterrupt:
        logger.info("\n⚠️ Process interrupted by user")
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
    finally:
        # Stop client
        await sender.stop_client()


if __name__ == "__main__":
    asyncio.run(main())
