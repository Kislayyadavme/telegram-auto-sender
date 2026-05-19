"""
TELEGRAM AUTO MESSAGE SENDER - SETUP GUIDE
==========================================

🔧 PREREQUISITES:
1. Python 3.8+ installed
2. Telegram account (personal, not bot)
3. API credentials from https://my.telegram.org

📋 INSTALLATION STEPS:
"""

# Step 1: Install Required Libraries
print("""
STEP 1: INSTALL DEPENDENCIES
═══════════════════════════════

Run this command in terminal/command prompt:

pip install telethon

OR for better compatibility:

pip install -r requirements.txt


STEP 2: GET TELEGRAM API CREDENTIALS
═════════════════════════════════════

1. Go to https://my.telegram.org/auth/login
2. Login with your phone number
3. Go to "API development tools"
4. Create new application
5. Fill in the form (any name/description)
6. Copy API_ID and API_HASH
7. Keep these credentials SECRET!


STEP 3: CONFIGURE THE SCRIPT
════════════════════════════

Open telegram_auto_sender.py and update:

# Line 25-27:
API_ID = "YOUR_API_ID"              # Paste your API ID (number)
API_HASH = "YOUR_API_HASH"          # Paste your API Hash (string)
PHONE_NUMBER = "+91XXXXXXXXXX"      # Your phone number with country code


STEP 4: ADD TELEGRAM GROUPS
═══════════════════════════

In TELEGRAM_GROUPS list (around line 80), add your groups:

TELEGRAM_GROUPS = [
    "group_username_1",    # Group username without @
    "group_username_2",
    "@channel_name",       # Channel username with @
    123456789,            # Group/Channel ID (number)
    "another_group",
]

HOW TO GET GROUP USERNAME:
- Open group → Info → Copy username from top
- OR use group ID (ask in group with /id bot)


STEP 5: CUSTOMIZE MESSAGE (OPTIONAL)
════════════════════════════════════

The message is already formatted beautifully with symbols.
If you want to change it, edit CUSTOM_MESSAGE variable.

SYMBOLS YOU CAN USE:
⚙️ ⏳ 🚀 💰 ✅ ❌ ⚡ 🔒 📌 🎯
🎬 🎵 💬 🤖 📦 🎥 🍌 🎮 📚 🎨
🚫 🛍️ 🚀 💳 📱 ⚡ 🎁 💎 🔥 👑


STEP 6: CONFIGURE TIMING
════════════════════════

Edit these values for safety:

# Around line 82-84:
DELAY_BETWEEN_GROUPS = 15     # Wait 15 seconds between groups
DELAY_BETWEEN_ATTEMPTS = 5    # Wait 5 seconds between retries
MAX_RETRIES = 3               # Max retry attempts


RECOMMENDATION FOR SAFETY:
• DELAY_BETWEEN_GROUPS = 20-30 seconds (safer)
• DELAY_BETWEEN_ATTEMPTS = 10 seconds
• MAX_RETRIES = 2-3


STEP 7: RUN THE SCRIPT
═════════════════════

In terminal/command prompt:

python telegram_auto_sender.py

On first run:
- It will ask for verification code
- Telegram will send code to your phone
- Enter the code when prompted
- Session file will be created automatically


⚙️ FEATURES:
════════════

✅ Automatic login with session saving
✅ Handles rate limiting (FloodWaitError)
✅ Automatic retry mechanism
✅ Detailed logging to file and console
✅ Beautiful custom message with symbols
✅ Error detection and skipping
✅ Summary report at the end
✅ Safe delays between messages
✅ Admin/Ban detection


📊 LOG FILES:
═════════════

telegram_sender.log - All activities logged
Shows: ✅ Success, ❌ Failed, ⚠️ Skipped


⚠️ IMPORTANT WARNINGS:
══════════════════════

1. Use REASONABLE delays (15-30 seconds minimum)
2. Don't send spam/unrelated messages
3. Only send to relevant groups
4. Respect group rules and Telegram ToS
5. Keep API credentials SECRET
6. Don't share session files
7. Use for MARKETING/ANNOUNCEMENTS only
8. First violation = warning, repeat = ban


🔒 SECURITY TIPS:
═════════════════

1. Never hardcode phone number in production
2. Store API credentials in .env file
3. Delete session file if sharing computer
4. Use VPN if in restricted regions
5. Keep telethon library updated
6. Don't use on proxies (slows down)


🐛 TROUBLESHOOTING:
═══════════════════

Problem: "Error: 401 Unauthorized"
Solution: Check API_ID and API_HASH

Problem: "Flood wait error"
Solution: Increase DELAY_BETWEEN_GROUPS

Problem: "User banned in channel"
Solution: Normal - script skips these

Problem: "Chat admin required"
Solution: You need admin rights in that group

Problem: "Connection error"
Solution: Check internet, try VPN, check firewall


📞 SUPPORT:
═══════════

If issues occur:
1. Check telegram_sender.log file
2. Verify group usernames are correct
3. Make sure you're member of all groups
4. Check internet connection
5. Try with 1 group first


═════════════════════════════════════════════
Created for safe, automated messaging
Use responsibly and follow all rules
═════════════════════════════════════════════
""")
