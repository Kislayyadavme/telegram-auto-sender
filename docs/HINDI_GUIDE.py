"""
🇮🇳 TELEGRAM AUTO MESSAGE SENDER - HINDI GUIDE
================================================

⚙️ TELEGRAM AUTO SENDER - HINDĪ MEIN SAMJHAAYĀ GAYĀ

🔴 PEHLE 3 CHEEZON KO EDIT KARO (BAS ITNA KAAFI HAI):

1️⃣ TELEGRAM CREDENTIALS NIKĀLEIN:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Step 1: https://my.telegram.org par jayein
Step 2: Apne phone number se login karo
Step 3: "API development tools" par click karo
Step 4: App create karo
Step 5: API_ID aur API_HASH copy karo

📝 Telegram_quick_start.py mein paste karo:
- API_ID = "YAHAN PASTE KARO"
- API_HASH = "YAHAN PASTE KARO"
- PHONE = "+91XXXXXXXXXX"


2️⃣ APNE GROUPS ADD KARO:
━━━━━━━━━━━━━━━━━━━━━━━
GROUPS = [
    "group_name_1",      # Apne groups likho
    "group_name_2",      # Aur groups
    "@channel_name",     # Channels ke liye @ use karo
]

Groups ke names kaise nikaalein?
- Group kholo
- Top par group name dekho
- @group_name copy karo
- Bas username likho (@ chhodo)


3️⃣ MESSAGE PEHLE SE READY HAI:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Message pehle se khubsoorat hai emojis ke saath.
Kuch change karna ho toh:
CUSTOM_MESSAGE = """
  Apna message likho yahan
"""


✅ AB SIRF RUN KARO:
═════════════════════

Command line mein likho:
python telegram_quick_start.py

Phir:
1. Script Telegram se connect hoga
2. Phone par code aayega
3. Code command line mein likho
4. Messages bhejne shuru ho jaayenge!


⚠️ KUCH IMPORTANT BAATEIN:
═════════════════════════

❌ GALAT KAAM:
• Message bhejne ke beech 10 se kaam delay na rakhna (pata chal jayega)
• Spam ya galat message na bhejo
• Group ke rules ko respect karo
• Bahut saare groups ek saath na maaro

✅ SAHI KAAM:
• 20-30 seconds ka delay rakho (safe hai)
• Relevant groups ko hi message bhejo
• Marketing/announcement ke liye use karo
• Pehle ek-do groups se test karo


📊 KYA HOTA HAI:
════════════════

1. Script chalti hai
2. Aapne group ko message bheji jaati hai
3. 20 second wait (ya jo timing set ki ho)
4. Dusre group ko message jati hai
5. Aur ye sab repeat hota hai

Agar kuch problem aata hai:
- Group skip hota hai (admin required, banned, etc)
- Script next group try karti hai
- Log file mein sab likhta hai


🔧 TIMING CHANGE KARNA HO:
═══════════════════════════

DELAY_BETWEEN_GROUPS = 20  ← Ye number badlo

20 = 20 seconds
30 = 30 seconds
15 = 15 seconds

Jitna zyada number, utna zyada safe!


🎯 MESSAGE CUSTOMIZE KARNA:
════════════════════════════

Apna message likhna hai toh:

MESSAGE = """
⚙️ APNA HEADING ⚙️

🎯 Pehli cheez
🎯 Dusri cheez

💰 CONTACT:
💬 DM @your_username
"""

Emojis use karo:
💰 💬 ✅ ❌ ⚡ 🔒 📌 🚀
🎯 🎬 🎵 📱 💳 📦 🎥 🎮


🚀 PURA PROCESS:
════════════════

1. telegram_quick_start.py kholo
   ↓
2. API_ID, API_HASH, PHONE set karo
   ↓
3. GROUPS list mein apne groups add karo
   ↓
4. Command line mein: python telegram_quick_start.py
   ↓
5. Code enter karo jab aaaye
   ↓
6. Messages bhejne shuru ho jaayengi
   ↓
7. Log dekho (telegram_sender.log)


📋 LOG FILE KAISE DEKHO:
═════════════════════════

telegram_sender.log file mein likha hota hai:
✅ Success: 10  (10 groups ko successfully bhej diya)
❌ Failed: 2   (2 groups mein error aya)
⚠️ Skipped: 1  (1 group skip ho gaya)


❓ COMMON PROBLEMS:
════════════════════

Q1: "Error: 401 Unauthorized" a raha hai
A1: Check karo API_ID aur API_HASH sahi hain

Q2: "Flood wait error" aata hai
A2: DELAY_BETWEEN_GROUPS ko 30+ kar do

Q3: "User banned in channel" likhta hai
A3: Normal hai, script automatically skip kar deta hai

Q4: "Chat admin required"
A4: Usme admin rights ho toh message bhej sakta hai

Q5: Telegram code nahi aa raha?
A5: Internet check karo, 2-3 second rukne do, phir retry karo


💡 TIPS:
═════════

1. Pehle ek-do groups se test karo
2. Logs dekh ke verify karo sab sahi chal raha hai
3. Message achche se likho, spam na dikhao
4. Groups select karte samay relevant groups select karo
5. Contact info likha karo message mein


🔐 SECURITY:
═════════════

Ye kadam follow karo:
✅ API credentials secret rakho
✅ Session file share na karo
✅ Strong password use karo Telegram mein
✅ Public WiFi par run na karo
✅ 2FA enable karo Telegram account par


📞 HELP:
═════════

Agar kuch problem aaye:
1. telegram_sender.log dekho
2. README.md padho
3. Group names check karo (sahi likhe ho?)
4. Internet check karo
5. Pehle single group se test karo


═══════════════════════════════════════════════════════════

🎉 BAŠ ITNA KAAFI HAI!

Ek baar sahi se setup kar do, phir bas run karo.
Script baaki kaam apne aap kar dega!

Good luck! 🚀

═══════════════════════════════════════════════════════════
"""

print(__doc__)
