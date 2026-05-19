"""
⚡ QUICK START GUIDE - HOSTING SETUP
Get your bot running in minutes!
"""

print("""

╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║               🚀 TELEGRAM AUTO SENDER - QUICK START 🚀                   ║
║                                                                           ║
║                          HOSTING READY VERSION                            ║
║                     No Terminal Input Required                            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝


⏱️ TIME REQUIRED: 30 MINUTES TOTAL


📋 BEFORE YOU START
═══════════════════════════════════════════════════════════════════════════

✅ Have a Telegram account
✅ Have a GitHub account (for deployment)
✅ Have a Render/Railway account (free)
✅ Have internet connection
✅ Have a text editor


STEP 1️⃣: GET CREDENTIALS (5 MINUTES)
═══════════════════════════════════════════════════════════════════════════

A. Create Your Telegram Bot
──────────────────────────────
1. Open Telegram
2. Search for: @BotFather
3. Send: /start
4. Send: /newbot
5. Give it a name: "Telegram Auto Sender"
6. Give it a username: "telegram_auto_sender_bot"
7. Copy the TOKEN you receive
   (Looks like: 123456789:ABCdef...)

✅ Save this token somewhere safe!


B. Get Telegram API Credentials
─────────────────────────────────
1. Go to: https://my.telegram.org
2. Login with your phone number
3. Click: "API development tools"
4. Click: "Create application"
5. Fill the form (any name/description)
6. Note: API ID (number)
7. Note: API HASH (long string)

✅ Save both API ID and API HASH!


STEP 2️⃣: DOWNLOAD & SETUP (5 MINUTES)
═══════════════════════════════════════════════════════════════════════════

A. Download Files
──────────────────
1. Download all files from output
2. Create folder: telegram-auto-sender
3. Move all files to that folder


B. Setup Environment Variables
────────────────────────────────
1. Create file: .env
2. Open with text editor
3. Copy and fill:

   BOT_TOKEN=PASTE_YOUR_BOT_TOKEN_HERE
   API_ID=PASTE_YOUR_API_ID_HERE
   API_HASH=PASTE_YOUR_API_HASH_HERE
   FLASK_PORT=5000
   ENV=production

4. Save file


⚠️ IMPORTANT:
- DON'T share .env file
- DON'T commit to GitHub
- Keep it private!


STEP 3️⃣: TEST LOCALLY (10 MINUTES)
═══════════════════════════════════════════════════════════════════════════

A. Install Requirements
────────────────────────
Open terminal/command prompt:

$ pip install -r requirements.txt


B. Run Bot
──────────
Open Terminal 1:

$ python telegram_bot_manager_v2.py

Expected output:
✅ Bot started successfully
🤖 Bot is running...


C. Run Dashboard
─────────────────
Open Terminal 2:

$ python web_dashboard.py

Expected output:
Running on http://localhost:5000


D. Test Everything
────────────────────
1. Open Telegram
2. Find your bot
3. Send: /start
4. Click "🔐 Create Session"
5. Send your phone number: +91XXXXXXXXXX
6. Enter verification code
7. Done! Session created

8. Open browser: http://localhost:5000
9. See dashboard working
10. Status should show: "Session Active"

✅ If everything works, you're ready!


STEP 4️⃣: DEPLOY TO HOSTING (10 MINUTES)
═══════════════════════════════════════════════════════════════════════════

RECOMMENDED: RENDER.COM (Free & Easy)
═════════════════════════════════════════

A. Prepare GitHub
──────────────────
1. Create GitHub account (if not have)
2. Create new repository
3. Name it: telegram-auto-sender

In terminal:
$ cd telegram-auto-sender
$ git init
$ git add .
$ git commit -m "Initial commit"
$ git branch -M main
$ git remote add origin https://github.com/YOUR_USERNAME/telegram-auto-sender
$ git push -u origin main

⚠️ Make sure .env is in .gitignore!


B. Deploy to Render
────────────────────
1. Go to: https://render.com
2. Click: "New +"
3. Click: "Web Service"
4. Select: GitHub repository
5. Select: telegram-auto-sender repo
6. Render will auto-detect everything
7. Just fill settings:

   Name: telegram-auto-sender
   Build Command: pip install -r requirements.txt
   Start Command: python web_dashboard.py
   Region: Choose nearest to you

8. Click: "Create Web Service"
9. Wait for deployment (2-3 minutes)
10. Your URL: https://telegram-auto-sender.onrender.com


C. Add Bot as Background Worker
─────────────────────────────────
In Render Dashboard:

1. Click your project
2. Click: "New +"
3. Click: "Background Worker"
4. Select same: telegram-auto-sender repo

   Name: telegram-bot
   Build Command: pip install -r requirements.txt
   Start Command: python telegram_bot_manager_v2.py
   Region: Same as web service

5. Click: "Create Background Worker"


D. Set Environment Variables
───────────────────────────────
For Web Service:
1. Click Service
2. Go to "Environment"
3. Add variables:
   - BOT_TOKEN = your_token
   - API_ID = your_api_id
   - API_HASH = your_api_hash

For Background Worker:
1. Click Worker
2. Go to "Environment"
3. Add same variables

4. Click "Save"
5. Services auto-redeploy


✅ YOUR BOT IS NOW LIVE!

Dashboard URL: https://telegram-auto-sender.onrender.com
Bot is running: Check Telegram


ALTERNATIVE: RAILWAY.APP (Also Free)
═════════════════════════════════════

1. Go to: https://railway.app
2. Login with GitHub
3. Click: "New Project"
4. Click: "Deploy from GitHub"
5. Select: telegram-auto-sender repo
6. Add variables in "Variables" tab:
   - BOT_TOKEN
   - API_ID
   - API_HASH
7. Railway auto-deploys!
8. Get URL from dashboard


STEP 5️⃣: USE YOUR BOT (ALWAYS)
═══════════════════════════════════════════════════════════════════════════

Now that your bot is hosted, use it like this:

1. Open Telegram
2. Find your bot
3. Send: /start
4. You'll see menu:
   - 🔐 Create Session
   - 📤 Broadcast
   - 📊 Status
   - ℹ️ Help

5. Create Session:
   → Send phone number
   → Send verification code
   → Done!

6. Use Broadcast:
   → Send groups (group1,group2,@channel)
   → Send your message
   → Broadcasting starts!

7. Monitor Dashboard:
   → Go to your URL
   → See real-time stats
   → Check activity log


🎯 YOUR WORKFLOW
═══════════════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────┐
│                   TELEGRAM BOT                          │
│                                                         │
│  /start → Create Session → Send Message → Broadcast    │
│                                                         │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│              WEB DASHBOARD                              │
│                                                         │
│  Monitor → Statistics → Logs → Settings                │
│                                                         │
└─────────────────────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│         TELEGRAM GROUPS/CHANNELS                        │
│                                                         │
│  Message Delivered → User Views → Engagement           │
│                                                         │
└─────────────────────────────────────────────────────────┘


💡 TIPS & TRICKS
═══════════════════════════════════════════════════════════════════════════

HOSTING TIPS:
─────────────
✅ Keep environment variables safe
✅ Monitor bot logs regularly
✅ Restart services if needed
✅ Back up session files

BOT TIPS:
─────────
✅ Always use realistic message delays (20+ seconds)
✅ Only send to relevant groups
✅ Respect group rules
✅ Monitor send success rate

DASHBOARD TIPS:
────────────────
✅ Check stats regularly
✅ Review activity logs
✅ Adjust settings as needed
✅ Monitor for errors


⚠️ COMMON ISSUES & FIXES
═══════════════════════════════════════════════════════════════════════════

ISSUE: Bot not responding
FIX:
1. Check BOT_TOKEN is correct
2. Check bot is running (Render logs)
3. Restart background worker in Render
4. Wait 1-2 minutes

ISSUE: Dashboard not loading
FIX:
1. Check web service is running
2. Wait 2-3 minutes for deployment
3. Clear browser cache
4. Try incognito mode

ISSUE: Can't create session
FIX:
1. Verify API_ID and API_HASH
2. Check internet connection
3. Try again with correct phone format
4. Check logs for specific error

ISSUE: Messages not sending
FIX:
1. Verify you're member of all groups
2. Check group doesn't need admin rights
3. See dashboard activity log
4. Check message isn't too long

ISSUE: Environment variables not working
FIX:
1. Add variables in Render/Railway dashboard
2. Restart services
3. Wait 30 seconds for effect
4. Check in logs


🚀 SCALING UP
═══════════════════════════════════════════════════════════════════════════

When you need more:

RENDER FREE → RENDER PAID:
- Better performance
- More storage
- Faster deployments
- 24/7 uptime

RAILWAY FREE → RAILWAY PAID:
- More compute
- Custom domains
- Better support
- Production ready

HEROKU (if needed):
- Most reliable
- Best documentation
- Paid only
- Enterprise grade


📞 SUPPORT & HELP
═══════════════════════════════════════════════════════════════════════════

Having issues?

1. Check logs:
   - Render: Dashboard → Logs
   - Railway: Logs tab
   - Heroku: $ heroku logs --tail

2. Read documentation:
   - README_NEW_SYSTEM.md (complete guide)
   - HOSTING_DEPLOYMENT_GUIDE.py (detailed setup)

3. Verify configuration:
   - Check .env file
   - Verify credentials
   - Test locally first

4. Check official docs:
   - Render: https://render.com/docs
   - Railway: https://docs.railway.app
   - Heroku: https://devcenter.heroku.com


🎓 LEARNING RESOURCES
═══════════════════════════════════════════════════════════════════════════

Telegram:
- Bot API: https://core.telegram.org/bots/api
- Python Telethon: https://docs.telethon.dev

Hosting:
- Render: https://render.com/docs
- Railway: https://docs.railway.app
- Heroku: https://devcenter.heroku.com

Python:
- Flask: https://flask.palletsprojects.com
- Async: https://docs.python.org/3/library/asyncio.html


═══════════════════════════════════════════════════════════════════════════

✅ YOU'RE ALL SET!

Your Telegram Auto Sender Bot is now:
✓ Set up locally
✓ Deployed to hosting
✓ Running 24/7
✓ Accessible via bot
✓ Monitored via dashboard

Start using it now!

═══════════════════════════════════════════════════════════════════════════

Questions? Check documentation files!

Made with ❤️ for everyone
2024 © All Rights Reserved

═══════════════════════════════════════════════════════════════════════════
""")
