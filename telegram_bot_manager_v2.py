"""
🤖 TELEGRAM BOT MANAGER - COMPLETE IMPLEMENTATION
Proper event handlers and session management
No terminal input required - All through Telegram Bot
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
from telethon.tl.functions.auth import SendCodeRequestRequest
from telethon.tl.functions.channels import JoinChannelRequest

# ═════════════════════════════════════════════════════════════════
# 📋 CONFIGURATION
# ═════════════════════════════════════════════════════════════════

BOT_TOKEN = "8821493954:AAFq_3lBHYUahOanJgIVcV3HielzuPPLRTk"
BOT_USERNAME = "myhoostro_bot"  # Your bot username

API_ID = "21952127"
API_HASH = "e0a3741bb3b132947d86d8fc6218eebe"

DATA_DIR = "bot_data"
LOG_DIR = "bot_logs"

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# ═════════════════════════════════════════════════════════════════
# 📊 LOGGING
# ═════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'{LOG_DIR}/bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ═════════════════════════════════════════════════════════════════
# 💾 USER DATA STORAGE
# ═════════════════════════════════════════════════════════════════

class UserDataManager:
    """Manages user-specific data"""
    
    def __init__(self):
        self.data_file = os.path.join(DATA_DIR, 'user_data.json')
        self.data = self.load()
    
    def load(self) -> Dict:
        """Load user data"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save(self):
        """Save user data"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def get_user(self, user_id: int) -> Dict:
        """Get user data"""
        return self.data.get(str(user_id), {})
    
    def set_user(self, user_id: int, data: Dict):
        """Set user data"""
        self.data[str(user_id)] = data
        self.save()
    
    def update_user(self, user_id: int, key: str, value):
        """Update user data"""
        user_data = self.get_user(user_id)
        user_data[key] = value
        self.set_user(user_id, user_data)

# ═════════════════════════════════════════════════════════════════
# 🤖 BOT MANAGER
# ═════════════════════════════════════════════════════════════════

class TelegramBotManager:
    """Main bot manager"""
    
    def __init__(self, bot_token: str, api_id: str, api_hash: str):
        self.bot_token = bot_token
        self.api_id = api_id
        self.api_hash = api_hash
        self.bot_client = None
        self.user_clients: Dict[int, TelegramClient] = {}
        self.data_manager = UserDataManager()
        self.broadcasts_running = {}
    
    async def start(self):
        """Start bot"""
        try:
            self.bot_client = TelegramClient('bot_session', self.api_id, self.api_hash)
            await self.bot_client.start(bot_token=self.bot_token)
            logger.info("✅ Bot started successfully")
            
            # Register handlers
            self.bot_client.add_event_handler(self.handle_start, events.NewMessage(pattern='/start'))
            self.bot_client.add_event_handler(self.handle_create_session, 
                                            events.CallbackQuery(data=b'create_session'))
            self.bot_client.add_event_handler(self.handle_broadcast, 
                                            events.CallbackQuery(data=b'broadcast'))
            self.bot_client.add_event_handler(self.handle_status, 
                                            events.CallbackQuery(data=b'status'))
            self.bot_client.add_event_handler(self.handle_message, events.NewMessage())
            
            await self.bot_client.run_until_disconnected()
        except Exception as e:
            logger.error(f"❌ Bot error: {e}")
    
    async def handle_start(self, event):
        """Handle /start command"""
        user_id = event.sender_id
        logger.info(f"📥 /start from user {user_id}")
        
        buttons = [
            [{"text": "🔐 Create Session", "callback_data": "create_session"}],
            [{"text": "📤 Broadcast", "callback_data": "broadcast"}],
            [{"text": "📊 Status", "callback_data": "status"}],
            [{"text": "ℹ️ Help", "callback_data": "help"}],
        ]
        
        welcome_text = f"""
╔═══════════════════════════════════════╗
║  🚀 TELEGRAM AUTO SENDER BOT 🚀      ║
║                                       ║
║  Advanced Hosting-Friendly Setup      ║
║  No Terminal Required!                ║
╚═══════════════════════════════════════╝

👋 Welcome! I'm your Telegram Auto Sender Bot.

I'll help you:
✅ Create a session without terminal
✅ Configure groups and messages
✅ Send messages automatically
✅ Monitor progress

👤 Your ID: {user_id}

Select an option below to start:
"""
        
        await event.respond(welcome_text, buttons=buttons)
    
    async def handle_create_session(self, event):
        """Handle session creation"""
        await event.edit("📱 Please send your phone number\n(Format: +91XXXXXXXXXX)")
        
        user_id = event.sender_id
        user_data = self.data_manager.get_user(user_id)
        user_data['waiting_for'] = 'phone'
        self.data_manager.set_user(user_id, user_data)
    
    async def handle_broadcast(self, event):
        """Handle broadcast"""
        user_id = event.sender_id
        user_data = self.data_manager.get_user(user_id)
        
        if not user_data.get('session_created'):
            await event.edit("❌ Session not created yet!\n\nPlease create session first using 'Create Session'")
            return
        
        await event.edit("📋 Send groups (comma separated)\nExample: group1,group2,@channel")
        user_data['waiting_for'] = 'groups'
        self.data_manager.set_user(user_id, user_data)
    
    async def handle_status(self, event):
        """Handle status check"""
        user_id = event.sender_id
        user_data = self.data_manager.get_user(user_id)
        
        session_status = "✅ Created" if user_data.get('session_created') else "❌ Not Created"
        phone = user_data.get('phone', 'Not set')
        groups = user_data.get('groups', [])
        
        status_text = f"""
📊 STATUS

🔐 Session: {session_status}
📱 Phone: {phone}
📋 Groups: {len(groups)} configured
📝 Message: {'Set' if user_data.get('message') else 'Not set'}
⏱️ Last broadcast: {user_data.get('last_broadcast', 'Never')}
"""
        
        await event.edit(status_text)
    
    async def handle_message(self, event):
        """Handle incoming messages"""
        if event.is_private:
            user_id = event.sender_id
            user_data = self.data_manager.get_user(user_id)
            waiting_for = user_data.get('waiting_for')
            
            # Phone number
            if waiting_for == 'phone':
                phone = event.message.text.strip()
                if phone.startswith('+'):
                    self.data_manager.update_user(user_id, 'phone', phone)
                    await self._request_code(user_id, phone, event)
                else:
                    await event.respond("❌ Invalid format. Use: +91XXXXXXXXXX")
            
            # Verification code
            elif waiting_for == 'code':
                code = event.message.text.strip()
                self.data_manager.update_user(user_id, 'code', code)
                await self._verify_code(user_id, event)
            
            # 2FA password
            elif waiting_for == 'password':
                password = event.message.text
                self.data_manager.update_user(user_id, 'password', password)
                await self._verify_password(user_id, event)
            
            # Groups list
            elif waiting_for == 'groups':
                groups = [g.strip() for g in event.message.text.split(',')]
                self.data_manager.update_user(user_id, 'groups', groups)
                
                await event.respond(
                    f"✅ Groups saved: {len(groups)} groups\n\n"
                    f"Now send the message to broadcast:"
                )
                self.data_manager.update_user(user_id, 'waiting_for', 'message')
            
            # Message
            elif waiting_for == 'message':
                message = event.message.text
                self.data_manager.update_user(user_id, 'message', message)
                
                await event.respond(
                    f"✅ Message saved!\n\n"
                    f"📊 Ready to broadcast to {len(user_data.get('groups', []))} groups\n\n"
                    f"Use /start to return to menu"
                )
                self.data_manager.update_user(user_id, 'waiting_for', '')
    
    async def _request_code(self, user_id: int, phone: str, event):
        """Request verification code"""
        try:
            # Create user-specific client
            user_client = TelegramClient(
                os.path.join(DATA_DIR, f'user_{user_id}_session'),
                self.api_id,
                self.api_hash
            )
            
            await user_client.connect()
            result = await user_client.send_code_request(phone)
            
            self.user_clients[user_id] = user_client
            self.data_manager.update_user(user_id, 'waiting_for', 'code')
            
            await event.respond(
                f"📨 Verification code sent!\n\n"
                f"📍 Phone: {phone}\n"
                f"👉 Send the 5-digit code:"
            )
            logger.info(f"✅ Code requested for {phone}")
        except PhoneNumberInvalidError:
            await event.respond("❌ Invalid phone number")
        except Exception as e:
            await event.respond(f"❌ Error: {str(e)}")
            logger.error(f"Error requesting code: {e}")
    
    async def _verify_code(self, user_id: int, event):
        """Verify code"""
        try:
            user_data = self.data_manager.get_user(user_id)
            phone = user_data.get('phone')
            code = user_data.get('code')
            
            if user_id not in self.user_clients:
                await event.respond("❌ Session expired. Try again with /start")
                return
            
            user_client = self.user_clients[user_id]
            await user_client.sign_in(phone, code)
            
            self.data_manager.update_user(user_id, 'session_created', True)
            self.data_manager.update_user(user_id, 'waiting_for', '')
            
            await event.respond(
                "✅ Session created successfully!\n\n"
                "🎉 Your Telegram account is now ready.\n"
                "📤 You can start broadcasting messages!\n\n"
                "Use /start to continue"
            )
            logger.info(f"✅ Session created for user {user_id}")
        except SessionPasswordNeededError:
            await event.respond(
                "🔐 Two-factor authentication is enabled.\n"
                "👉 Send your password:"
            )
            self.data_manager.update_user(user_id, 'waiting_for', 'password')
        except Exception as e:
            await event.respond(f"❌ Verification failed: {str(e)}\n\nTry /start again")
            logger.error(f"Code verification error: {e}")
    
    async def _verify_password(self, user_id: int, event):
        """Verify 2FA password"""
        try:
            user_data = self.data_manager.get_user(user_id)
            password = user_data.get('password')
            
            if user_id not in self.user_clients:
                await event.respond("❌ Session expired. Try again with /start")
                return
            
            user_client = self.user_clients[user_id]
            await user_client.sign_in(password=password)
            
            self.data_manager.update_user(user_id, 'session_created', True)
            self.data_manager.update_user(user_id, 'waiting_for', '')
            
            await event.respond(
                "✅ Logged in successfully!\n\n"
                "🎉 Your Telegram account is now ready.\n"
                "📤 You can start broadcasting messages!\n\n"
                "Use /start to continue"
            )
        except Exception as e:
            await event.respond(f"❌ Password verification failed: {str(e)}")

# ═════════════════════════════════════════════════════════════════
# 🚀 MAIN
# ═════════════════════════════════════════════════════════════════

async def main():
    """Start bot manager"""
    manager = TelegramBotManager(BOT_TOKEN, API_ID, API_HASH)
    await manager.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("🛑 Bot stopped by user")
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
