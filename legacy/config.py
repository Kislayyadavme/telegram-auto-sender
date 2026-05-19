"""
ADVANCED CONFIGURATION
Safe and undetectable settings
"""

# ═══════════════════════════════════════════════════════════════
# 📱 TELEGRAM CREDENTIALS
# ═══════════════════════════════════════════════════════════════

CREDENTIALS = {
    "api_id": "YOUR_API_ID",           # Get from https://my.telegram.org
    "api_hash": "YOUR_API_HASH",       # Get from https://my.telegram.org
    "phone_number": "+91XXXXXXXXXX",   # Include country code
}

# ═══════════════════════════════════════════════════════════════
# 📋 TELEGRAM GROUPS/CHANNELS
# ═══════════════════════════════════════════════════════════════

GROUPS = {
    "premium_groups": [
        # High engagement groups
        # "group_name_1",
        # "group_name_2",
    ],
    
    "niche_groups": [
        # Targeted groups
        # "niche_group_1",
    ],
    
    "backup_groups": [
        # Backup list
        # "backup_group_1",
    ],
}

# ═══════════════════════════════════════════════════════════════
# ⏱️ TIMING PRESETS
# ═══════════════════════════════════════════════════════════════

TIMING_PRESETS = {
    "safe": {
        "delay_between_groups": 30,      # Very safe
        "delay_between_attempts": 15,
        "max_retries": 3,
        "description": "✅ Safest - Recommended"
    },
    
    "balanced": {
        "delay_between_groups": 20,      # Balanced
        "delay_between_attempts": 10,
        "max_retries": 2,
        "description": "⚖️ Balanced - Good speed"
    },
    
    "fast": {
        "delay_between_groups": 10,      # Fast but risky
        "delay_between_attempts": 5,
        "max_retries": 2,
        "description": "⚡ Fast - Use with caution"
    },
}

# SELECT YOUR PRESET (change to "safe", "balanced", or "fast")
ACTIVE_TIMING_PRESET = "safe"

# ═══════════════════════════════════════════════════════════════
# 💬 CUSTOM MESSAGES
# ═══════════════════════════════════════════════════════════════

MESSAGES = {
    "premium_methods": """⚙️ PREMIUM METHODS ⚙️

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
20% CUT AFTER CONFIRMED REFUND ✅""",

    "short_version": """⚙️ PREMIUM METHODS ⚙️

✅ YouTube • Spotify • ChatGPT
✅ Google Gemini • Amazon Prime
✅ Prime Video • Crunchyroll
✅ All Premium Accounts - 20-30 RS

💰 REFUNDZ TRICKS ✅
• Zepto • Blinkit • Meesho • Flipkart
• Amazon • Swiggy • Zomato • Instamart

✅ 100% SAFE & SECURE
💬 DM @Pikachuu_01x

#RefundTricks #PremiumAccounts""",

    "emoji_version": """⚙️ PREMIUM METHODS ⚙️

🎬 YOUTUBE • 🎵 SPOTIFY • 💬 CHATGPT
🤖 GEMINI • 📦 AMAZON • 🎥 PRIME VIDEO
🍌 CRUNCHYROLL • 🎮 PLAYSTORE • 🎨 CANVA

💰 REFUNDZ TRICKS ✅

🚀 Zepto • ⚡ Blinkit • 🌈 Meesho
📱 Flipkart • 💳 Amazon • 🍔 Swiggy
🍜 Zomato • 🏪 Instamart

✅ 100% SAFE PROCESS
🔒 SECURE & PROVEN
💬 DM @Pikachuu_01x

20% CUT AFTER REFUND ✅""",
}

# SELECT YOUR MESSAGE (change to message key above)
ACTIVE_MESSAGE = "premium_methods"

# ═══════════════════════════════════════════════════════════════
# 🔧 LOGGING CONFIGURATION
# ═══════════════════════════════════════════════════════════════

LOGGING_CONFIG = {
    "file": "telegram_sender.log",
    "level": "INFO",  # DEBUG, INFO, WARNING, ERROR
    "max_file_size": 5 * 1024 * 1024,  # 5MB
    "backup_count": 3,
}

# ═══════════════════════════════════════════════════════════════
# 🛡️ SAFETY FEATURES
# ═══════════════════════════════════════════════════════════════

SAFETY_CONFIG = {
    "skip_banned_users": True,
    "skip_admin_only_groups": True,
    "skip_broadcast_only": True,
    "handle_flood_wait": True,
    "auto_retry_failed": True,
    "verify_group_members": False,  # Set True to check group size
}

# ═══════════════════════════════════════════════════════════════
# 📊 MONITORING & STATISTICS
# ═══════════════════════════════════════════════════════════════

STATISTICS_CONFIG = {
    "track_success_rate": True,
    "track_failure_reasons": True,
    "save_detailed_report": True,
    "report_file": "telegram_report.json",
}

# ═══════════════════════════════════════════════════════════════
# 🔐 ADVANCED SECURITY
# ═══════════════════════════════════════════════════════════════

SECURITY_CONFIG = {
    "use_proxy": False,           # Set True to use proxy
    "proxy_ip": "127.0.0.1",
    "proxy_port": 8080,
    "session_name": "session_name",
    "use_connection_pool": True,
}

# ═══════════════════════════════════════════════════════════════
# 📈 PERFORMANCE TUNING
# ═══════════════════════════════════════════════════════════════

PERFORMANCE_CONFIG = {
    "max_concurrent_sends": 1,  # Keep at 1 for safety
    "connection_timeout": 30,
    "request_timeout": 30,
    "update_pool_size": 1,
}

# ═══════════════════════════════════════════════════════════════
# 🎯 SCHEDULING (OPTIONAL)
# ═══════════════════════════════════════════════════════════════

SCHEDULER_CONFIG = {
    "enabled": False,
    "run_at": "10:30",  # HH:MM format
    "run_daily": False,
    "run_every_hours": 0,
}

# ═══════════════════════════════════════════════════════════════
# 🚨 ALERT THRESHOLDS
# ═══════════════════════════════════════════════════════════════

ALERTS_CONFIG = {
    "alert_on_failure": True,
    "alert_on_ban": True,
    "failure_threshold": 0.3,  # Alert if >30% fail
}

# ═══════════════════════════════════════════════════════════════
# HELPER FUNCTIONS TO GET CURRENT CONFIG
# ═══════════════════════════════════════════════════════════════

def get_active_timing():
    """Get active timing configuration"""
    return TIMING_PRESETS[ACTIVE_TIMING_PRESET]

def get_active_message():
    """Get active message"""
    return MESSAGES[ACTIVE_MESSAGE]

def print_config():
    """Print current configuration"""
    print("\n" + "="*60)
    print("📋 CURRENT CONFIGURATION")
    print("="*60)
    print(f"⏱️  Timing Preset: {ACTIVE_TIMING_PRESET}")
    print(f"   {get_active_timing()['description']}")
    print(f"   Delay: {get_active_timing()['delay_between_groups']}s")
    print(f"\n💬 Message: {ACTIVE_MESSAGE}")
    print(f"   Message length: {len(get_active_message())} characters")
    print(f"\n📱 Groups: {len(sum(GROUPS.values(), []))} total groups")
    print("="*60 + "\n")

# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print_config()
