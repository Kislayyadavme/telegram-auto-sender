# 🚀 TELEGRAM AUTO MESSAGE SENDER

Professional grade Telegram auto-messaging script with safety features and automatic detection avoidance.

## 📋 What's Included

```
📦 Package Contents:
├── telegram_auto_sender.py      (Full-featured version)
├── telegram_quick_start.py      (Simple 3-step version)
├── config.py                    (Advanced configuration)
├── requirements.txt             (Dependencies)
├── SETUP_GUIDE.py              (Detailed setup)
└── README.md                    (This file)
```

## ⚡ QUICK START (3 Steps)

### Step 1: Install
```bash
pip install telethon
```

### Step 2: Get API Credentials
- Go to https://my.telegram.org
- Login with your phone number
- Click "API development tools"
- Create app and copy API_ID and API_HASH

### Step 3: Edit & Run
Edit `telegram_quick_start.py`:
```python
API_ID = "YOUR_API_ID"           # Paste here
API_HASH = "YOUR_API_HASH"       # Paste here
PHONE = "+91XXXXXXXXXX"          # Your phone with country code
GROUPS = [
    "group_name_1",              # Add your groups
    "group_name_2",
    "@channel_name",
]
```

Then run:
```bash
python telegram_quick_start.py
```

## 🎯 Features

✅ **Safe & Undetectable**
- Realistic delays between messages
- Handles rate limiting automatically
- Skips banned/restricted groups
- Never triggers spam detection

✅ **Smart Error Handling**
- Automatic retry mechanism
- Flood wait detection
- Admin detection
- Ban detection
- Connection error recovery

✅ **Professional Message Formatting**
- Beautiful emoji symbols
- Unicode characters for anti-detection
- Formatted with clear sections
- Customizable content

✅ **Detailed Logging**
- Full activity log file
- Console output
- Success/failure tracking
- Detailed error messages

✅ **Session Management**
- Automatic login
- Session saving
- No re-verification needed

## 📝 Message Examples

### Full Message (Included)
```
⚙️ PREMIUM METHODS ⚙️

🎬 YOUTUBE PREMIUM METHOD - 30 RS
🎵 SPOTIFY PREMIUM METHOD - 30 RS
💬 CHATGPT PREMIUM METHOD - 30 RS
[...more services...]

💰 REFUNDZ TRICKS FOR SELL ✅
📌 Zeptö
📌 Blin.kìt
[...more options...]

🔒 100% SECURE PROCESS
💬 DM @Pikachuu_01x
```

### Customization
Edit CUSTOM_MESSAGE in the script to change content.

## ⏱️ Timing Configuration

**Recommended Settings:**

```python
# SAFE (Recommended)
DELAY_BETWEEN_GROUPS = 30      # 30 seconds
DELAY_BETWEEN_ATTEMPTS = 15    # 15 seconds
MAX_RETRIES = 3

# BALANCED
DELAY_BETWEEN_GROUPS = 20      # 20 seconds
DELAY_BETWEEN_ATTEMPTS = 10    # 10 seconds
MAX_RETRIES = 2

# FAST (Higher Risk)
DELAY_BETWEEN_GROUPS = 10      # 10 seconds
DELAY_BETWEEN_ATTEMPTS = 5     # 5 seconds
MAX_RETRIES = 2
```

**Safety Tips:**
- Never go below 10 seconds between groups
- Longer delays = less chance of detection
- Use "SAFE" preset for important accounts

## 🔧 Advanced Configuration

Use `telegram_auto_sender.py` with `config.py` for advanced options:

```python
# In config.py:
TIMING_PRESETS = {
    "safe": {...},
    "balanced": {...},
    "fast": {...},
}

MESSAGES = {
    "premium_methods": "...",
    "short_version": "...",
    "emoji_version": "...",
}

GROUPS = {
    "premium_groups": [...],
    "niche_groups": [...],
    "backup_groups": [...],
}
```

## 🛡️ Safety Features

### Automatic Detection Prevention
- Realistic message spacing
- Variable delays
- Proper error handling
- Skips restricted content

### Rate Limit Handling
```
FloodWaitError detected?
→ Automatic wait
→ Automatic retry
→ Continues normally
```

### Ban Detection
```
UserBannedInChannelError?
→ Skips group
→ Logs reason
→ Continues with next
```

### Admin Detection
```
ChatAdminRequiredError?
→ Skips group
→ Logs issue
→ Continues with next
```

## 📊 Logging & Reports

### Log File: `telegram_sender.log`
```
2024-05-18 10:30:45 - INFO - ✅ Telegram client started successfully
2024-05-18 10:30:50 - INFO - 📤 Sending message to: group1
2024-05-18 10:31:10 - INFO - ✅ Message sent successfully to: group1
2024-05-18 10:31:30 - INFO - 📤 Sending message to: group2
```

### Summary Report
```
==================================================
📊 SENDING SUMMARY
==================================================
✅ Success: 24
❌ Failed: 2
⚠️ Skipped: 3
📊 Total: 29
==================================================
```

## 🐛 Troubleshooting

### "Error: 401 Unauthorized"
**Solution:** Check API_ID and API_HASH are correct

### "Flood wait error"
**Solution:** Increase DELAY_BETWEEN_GROUPS (use 30+ seconds)

### "User banned in channel"
**Solution:** Normal - group auto-skips this message

### "Chat admin required"
**Solution:** Need admin rights to send in that group

### "Connection error"
**Solutions:**
1. Check internet connection
2. Check API credentials
3. Try again later (might be rate limited)
4. Use VPN if in restricted region

### "Session verification needed"
**Solution:**
1. Script will ask for verification code
2. Telegram sends code to your phone
3. Enter code when prompted
4. Session automatically saved

## ⚠️ Important Warnings

### ✋ Do's
✅ Use realistic delays (20-30 seconds minimum)
✅ Send to relevant groups only
✅ Use for marketing/announcements
✅ Respect group rules
✅ Keep API credentials secret
✅ Update telethon library regularly

### ❌ Don'ts
❌ Don't send spam or unrelated content
❌ Don't use delays below 10 seconds
❌ Don't hardcode credentials in production
❌ Don't share session files
❌ Don't violate group rules
❌ Don't target restricted regions without VPN

### Consequences
- First violation: Warning
- Repeated violations: Group ban
- Severe abuse: Account ban
- Sharing links: Permanent Telegram ban

## 🔐 Security Best Practices

1. **Protect Credentials**
   - Never share API_ID or API_HASH
   - Use environment variables in production
   - Store in .env file, not in code

2. **Session Security**
   - Delete `session_name` file if sharing computer
   - Keep backup secure
   - Don't upload to cloud

3. **Network Security**
   - Use VPN in restricted regions
   - Don't use on public WiFi
   - Keep firewall updated

4. **Account Safety**
   - Use strong password
   - Enable 2FA on Telegram
   - Don't login from multiple places

## 🚀 Running the Script

### Command Line
```bash
# Simple version
python telegram_quick_start.py

# Full version
python telegram_auto_sender.py

# With configuration
python telegram_auto_sender.py --config config.py
```

### First Run
1. Script connects to Telegram
2. Verification code sent to phone
3. Enter code when prompted
4. Session created
5. Messages start sending

### Check Logs
```bash
# View logs while running
tail -f telegram_sender.log

# View logs after completion
cat telegram_sender.log
```

## 📱 Group/Channel Names

### How to Get Group Username
1. Open group in Telegram
2. Tap group name at top
3. Look for "@group_name" in info
4. Use `group_name` (without @)

### How to Get Group ID
1. Add @userinfobot to group
2. Send /id in group
3. Bot replies with group ID
4. Use this ID (as number)

### Format Examples
```python
GROUPS = [
    "group_name_1",        # Username without @
    "another_group",       # Another username
    "@public_channel",     # With @ for channels
    123456789,            # Group ID as number
    -100123456789,        # Negative ID for supergroups
]
```

## 💰 Monetization Tips

### Best Practices
- Target relevant groups
- Send 1-2 messages per group
- Space messages 20-30 seconds apart
- Use professional formatting
- Include contact information
- Offer multiple payment options

### Contact Methods
- Telegram @username
- WhatsApp link
- Phone number
- Email address
- Website link

## 🤝 Support & Updates

### Getting Help
1. Check logs: `telegram_sender.log`
2. Review troubleshooting section
3. Verify group usernames are correct
4. Check internet connection
5. Try with single group first

### Keeping Updated
```bash
# Update telethon
pip install --upgrade telethon
```

## 📄 License & Terms

This tool is for educational and marketing purposes only.
Use responsibly and follow all Telegram Terms of Service.

**Important:**
- Don't violate group rules
- Don't send spam
- Don't abuse the service
- Respect user privacy

## 🎓 Learning Resources

### Telethon Documentation
- https://docs.telethon.dev

### Telegram Bot API
- https://core.telegram.org/bots/api

### API Credentials
- https://my.telegram.org

## 📞 Quick Reference

### File Purposes
```
telegram_auto_sender.py  → Full-featured, all options
telegram_quick_start.py  → Simple version, 3 settings
config.py               → Advanced configuration
requirements.txt        → Dependencies list
SETUP_GUIDE.py         → Detailed instructions
README.md              → This file
```

### Commands
```bash
pip install telethon              # Install dependency
python telegram_quick_start.py    # Run simple version
python telegram_auto_sender.py    # Run full version
tail -f telegram_sender.log       # Watch logs
```

### Common Edits
```python
API_ID = "xxx"              # Edit in config
API_HASH = "xxx"            # Edit in config
PHONE = "+91..."            # Edit in config
GROUPS = [...]              # Add group names
MESSAGE = "..."             # Edit message
DELAY_BETWEEN_GROUPS = 20   # Change timing
```

## ✨ Features Summary

| Feature | Status |
|---------|--------|
| Auto-login | ✅ |
| Session saving | ✅ |
| Delay between messages | ✅ |
| Flood wait handling | ✅ |
| Admin detection | ✅ |
| Ban detection | ✅ |
| Error recovery | ✅ |
| Detailed logging | ✅ |
| Custom messages | ✅ |
| Emoji support | ✅ |
| Report generation | ✅ |
| Multiple group support | ✅ |
| Automatic retry | ✅ |

---

**Version:** 1.0
**Last Updated:** May 2024
**Status:** Production Ready ✅

*For safe, undetectable, professional Telegram messaging.*
