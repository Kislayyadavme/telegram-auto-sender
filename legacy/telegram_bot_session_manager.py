"""
🚀 TELEGRAM AUTO SENDER - BOT BASED SESSION MANAGER
Advanced hosting-friendly version with Telegram Bot integration
No terminal input required - All interaction through Telegram Bot
"""

import asyncio
import logging
import json
import os
from datetime import datetime
from typing import Optional, Dict, List
from telethon import TelegramClient, events
from telethon.errors import (
    FloodWaitError,
    ChatAdminRequiredError,
    UserBannedInChannelError,
    SessionPasswordNeededError,
    PhoneNumberInvalidError,
)
from telethon.tl.types import TypeInputPeerUser
from telethon.tl.functions.channels import JoinChannelRequest
import json

# ═════════════════════════════════════════════════════════════════
# 🔧 CONFIGURATION
# ═════════════════════════════════════════════════════════════════

# Bot Configuration
BOT_TOKEN = "8821493954:AAFq_3lBHYUahOanJgIVcV3HielzuPPLRTk"
BOT_USERNAME = "your_bot_username"  # Change this

# Telegram API Credentials
API_ID = "YOUR_API_ID"  # Get from https://my.telegram.org
API_HASH = "YOUR_API_HASH"  # Get from https://my.telegram.org

# Storage Configuration
SESSION_FILE = "telegram_session.json"
DATA_DIR = "data"
LOG_DIR = "logs"

# Create directories
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# ═════════════════════════════════════════════════════════════════
# 📋 LOGGING SETUP
# ═════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'{LOG_DIR}/bot_manager.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ═════════════════════════════════════════════════════════════════
# 💾 SESSION & DATA MANAGEMENT
# ═════════════════════════════════════════════════════════════════

class SessionManager:
    """Manages Telegram session data"""
    
    def __init__(self, session_file=SESSION_FILE):
        self.session_file = os.path.join(DATA_DIR, session_file)
        self.data = self.load()
    
    def load(self) -> Dict:
        """Load session data from file"""
        if os.path.exists(self.session_file):
            try:
                with open(self.session_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading session: {e}")
                return {}
        return {}
    
    def save(self):
        """Save session data to file"""
        try:
            with open(self.session_file, 'w') as f:
                json.dump(self.data, f, indent=2)
            logger.info("✅ Session saved")
        except Exception as e:
            logger.error(f"Error saving session: {e}")
    
    def set_phone(self, phone: str):
        """Store phone number"""
        self.data['phone'] = phone
        self.save()
    
    def get_phone(self) -> Optional[str]:
        """Get phone number"""
        return self.data.get('phone')
    
    def set_code(self, code: str):
        """Store verification code"""
        self.data['code'] = code
        self.save()
    
    def get_code(self) -> Optional[str]:
        """Get verification code"""
        return self.data.get('code')
    
    def set_password(self, password: str):
        """Store 2FA password"""
        self.data['password'] = password
        self.save()
    
    def get_password(self) -> Optional[str]:
        """Get 2FA password"""
        return self.data.get('password')
    
    def set_groups(self, groups: List[str]):
        """Store groups"""
        self.data['groups'] = groups
        self.save()
    
    def get_groups(self) -> List[str]:
        """Get groups"""
        return self.data.get('groups', [])
    
    def set_message(self, message: str):
        """Store message"""
        self.data['message'] = message
        self.save()
    
    def get_message(self) -> str:
        """Get message"""
        return self.data.get('message', '')
    
    def set_session_created(self, value: bool):
        """Mark session as created"""
        self.data['session_created'] = value
        self.save()
    
    def is_session_created(self) -> bool:
        """Check if session exists"""
        return self.data.get('session_created', False)

# ═════════════════════════════════════════════════════════════════
# 🤖 TELEGRAM BOT HANDLER
# ═════════════════════════════════════════════════════════════════

class TelegramBotManager:
    """Manages bot interactions for session setup"""
    
    def __init__(self, bot_token: str, api_id: str, api_hash: str):
        self.bot_token = bot_token
        self.api_id = api_id
        self.api_hash = api_hash
        self.bot_client = None
        self.user_client = None
        self.session_manager = SessionManager()
        self.user_id = None
        self.awaiting_code = False
        self.awaiting_phone = False
        self.awaiting_password = False
        self.awaiting_groups = False
        self.awaiting_message = False
        
    async def start_bot(self):
        """Start bot client"""
        try:
            self.bot_client = TelegramClient('bot_session', self.api_id, self.api_hash)
            await self.bot_client.start(bot_token=self.bot_token)
            logger.info("✅ Bot client started")
            return True
        except Exception as e:
            logger.error(f"❌ Bot start error: {e}")
            return False
    
    async def start_user_client(self, phone: str):
        """Start user client for message sending"""
        try:
            self.user_client = TelegramClient(
                f'user_session_{phone}',
                self.api_id,
                self.api_hash
            )
            await self.user_client.connect()
            logger.info(f"✅ User client connected for {phone}")
            return True
        except Exception as e:
            logger.error(f"❌ User client error: {e}")
            return False
    
    @events.on(self.bot_client)
    async def handle_start(event):
        """Handle /start command"""
        user_id = event.sender_id
        
        keyboard = [
            [{"text": "🔐 Create Session", "callback_data": "create_session"}],
            [{"text": "📤 Send Messages", "callback_data": "send_messages"}],
            [{"text": "📊 Status", "callback_data": "status"}],
            [{"text": "⚙️ Settings", "callback_data": "settings"}],
        ]
        
        welcome_text = """
╔═══════════════════════════════════════╗
║  🚀 TELEGRAM AUTO SENDER BOT 🚀      ║
║                                       ║
║  Advanced Hosting-Friendly Setup      ║
║  No Terminal Required!                ║
╚═══════════════════════════════════════╝

👋 Welcome! I'm your Telegram Auto Sender Bot.

I'll help you:
✅ Create a session without terminal input
✅ Configure groups and messages
✅ Send messages automatically
✅ Monitor progress

Select an option below to start:
"""
        
        await event.respond(
            welcome_text,
            buttons=keyboard
        )
    
    @events.on(self.bot_client)
    async def handle_callback(event):
        """Handle callback buttons"""
        data = event.data.decode() if isinstance(event.data, bytes) else event.data
        
        if data == "create_session":
            await event.edit("📱 Please send your phone number (with country code, e.g., +91XXXXXXXXXX)")
            self.awaiting_phone = True
        
        elif data == "send_messages":
            if not self.session_manager.is_session_created():
                await event.edit("❌ Session not created yet. Please create session first.")
            else:
                await event.edit("📋 Send the groups list (comma separated)\nExample: group1,group2,@channel")
                self.awaiting_groups = True
        
        elif data == "status":
            status_text = self._get_status_text()
            await event.edit(status_text)
        
        elif data == "settings":
            await event.edit("⚙️ Settings menu - Coming soon!")
    
    @events.on(self.bot_client)
    async def handle_message(event):
        """Handle user messages"""
        if event.message.text:
            text = event.message.text
            
            if self.awaiting_phone:
                if text.startswith('+'):
                    self.session_manager.set_phone(text)
                    await self._request_verification_code(text, event)
                    self.awaiting_phone = False
                else:
                    await event.respond("❌ Invalid format. Use: +91XXXXXXXXXX")
            
            elif self.awaiting_code:
                self.session_manager.set_code(text)
                await self._verify_code(event)
                self.awaiting_code = False
            
            elif self.awaiting_password:
                self.session_manager.set_password(text)
                await self._verify_password(event)
                self.awaiting_password = False
            
            elif self.awaiting_groups:
                groups = [g.strip() for g in text.split(',')]
                self.session_manager.set_groups(groups)
                await event.respond(f"✅ Groups saved:\n{', '.join(groups)}\n\nNow send the message to broadcast:")
                self.awaiting_message = True
                self.awaiting_groups = False
            
            elif self.awaiting_message:
                self.session_manager.set_message(text)
                await self._send_messages(event)
                self.awaiting_message = False
    
    async def _request_verification_code(self, phone: str, event):
        """Request verification code from Telegram"""
        try:
            if not await self.start_user_client(phone):
                await event.respond("❌ Failed to connect. Check API credentials.")
                return
            
            await self.user_client.send_code_request(phone)
            await event.respond(
                "📨 Verification code sent to your Telegram app.\n"
                "👉 Send the 5-digit code here:"
            )
            self.awaiting_code = True
        except PhoneNumberInvalidError:
            await event.respond("❌ Invalid phone number format")
        except Exception as e:
            await event.respond(f"❌ Error: {str(e)}")
    
    async def _verify_code(self, event):
        """Verify the code"""
        try:
            phone = self.session_manager.get_phone()
            code = self.session_manager.get_code()
            
            await self.user_client.sign_in(phone, code)
            self.session_manager.set_session_created(True)
            
            await event.respond(
                "✅ Session created successfully!\n\n"
                "Your Telegram account is now ready.\n"
                "You can now send messages using this bot.\n\n"
                "📤 Use /start to send messages"
            )
        except SessionPasswordNeededError:
            await event.respond(
                "🔐 Two-factor authentication enabled.\n"
                "👉 Send your password:"
            )
            self.awaiting_password = True
        except Exception as e:
            await event.respond(f"❌ Verification failed: {str(e)}\n\nTry again with /start")
    
    async def _verify_password(self, event):
        """Verify 2FA password"""
        try:
            password = self.session_manager.get_password()
            await self.user_client.sign_in(password=password)
            self.session_manager.set_session_created(True)
            
            await event.respond(
                "✅ Logged in successfully!\n\n"
                "Your Telegram account is now ready.\n"
                "📤 Use /start to send messages"
            )
        except Exception as e:
            await event.respond(f"❌ Password verification failed: {str(e)}")
    
    async def _send_messages(self, event):
        """Send messages to groups"""
        try:
            await event.respond("📤 Starting message broadcast...\n⏳ Processing...")
            
            groups = self.session_manager.get_groups()
            message = self.session_manager.get_message()
            
            if not groups or not message:
                await event.respond("❌ Missing groups or message")
                return
            
            success = 0
            failed = 0
            skipped = 0
            
            for group in groups:
                try:
                    logger.info(f"Sending to: {group}")
                    await self.user_client.send_message(group, message)
                    success += 1
                    
                except (ChatAdminRequiredError, UserBannedInChannelError):
                    skipped += 1
                except FloodWaitError as e:
                    await asyncio.sleep(e.seconds + 5)
                    try:
                        await self.user_client.send_message(group, message)
                        success += 1
                    except:
                        failed += 1
                except Exception as e:
                    logger.error(f"Error sending to {group}: {e}")
                    failed += 1
                
                await asyncio.sleep(20)  # Safe delay
            
            summary = (
                f"📊 BROADCAST COMPLETE\n\n"
                f"✅ Success: {success}\n"
                f"❌ Failed: {failed}\n"
                f"⚠️ Skipped: {skipped}\n"
                f"📊 Total: {success + failed + skipped}"
            )
            
            await event.respond(summary)
        
        except Exception as e:
            await event.respond(f"❌ Error: {str(e)}")
    
    def _get_status_text(self) -> str:
        """Get current status"""
        session_status = "✅ Created" if self.session_manager.is_session_created() else "❌ Not created"
        phone = self.session_manager.get_phone() or "Not set"
        groups_count = len(self.session_manager.get_groups())
        
        return (
            f"📊 STATUS\n\n"
            f"🔐 Session: {session_status}\n"
            f"📱 Phone: {phone}\n"
            f"📋 Groups: {groups_count}\n"
            f"📝 Message: {'Set' if self.session_manager.get_message() else 'Not set'}"
        )
    
    async def run(self):
        """Run bot"""
        if await self.start_bot():
            logger.info("🤖 Bot is running...")
            await self.bot_client.run_until_disconnected()

# ═════════════════════════════════════════════════════════════════
# 🚀 MAIN FUNCTION
# ═════════════════════════════════════════════════════════════════

async def main():
    """Start the bot manager"""
    manager = TelegramBotManager(BOT_TOKEN, API_ID, API_HASH)
    await manager.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("🛑 Bot stopped")
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
