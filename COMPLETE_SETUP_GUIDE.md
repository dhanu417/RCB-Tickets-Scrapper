# 🎟️ Complete Setup Guide - RCB Ticket Tracker

## ✅ Your System is Ready!

Current Status:
- ✅ Flask app running on http://192.168.1.105:5001
- ✅ Monitoring: RCB vs SRH tickets from shop.royalchallengers.com
- ✅ Real-time notifications (web + SMS framework)
- ✅ Works on home WiFi network
- 🔶 Ready for ANY WiFi setup (ngrok)

---

## 🌍 Access on ANY WiFi (3 Options)

### Option 1: Home WiFi Only (Current)
**Link:** `http://192.168.1.105:5001`

**Works on:**
- ✅ Your computer
- ✅ Friends on your WiFi
- ❌ Friends on mobile data
- ❌ Friends on different WiFi

**Setup:** Already working! No changes needed.

---

### Option 2: Mobile Hotspot (Your Phone)
**Your phone becomes WiFi router**

**Setup:**
1. Enable hotspot on your phone
2. Share hotspot WiFi name & password
3. Connect computer to your hotspot
4. Friends connect to same hotspot
5. Share: `http://192.168.1.105:5001`

**Works on:**
- ✅ Your computer
- ✅ Friends on your hotspot
- ❌ Friends on mobile data (unless using your hotspot)

**Uses:** Your phone's data/battery

---

### Option 3: ngrok (PUBLIC LINK) ⭐ RECOMMENDED
**Creates public tunnel - works ANYWHERE**

**Setup (5 minutes):**

```bash
# Step 1: Download ngrok
cd /Users/dhanu/ticket-availability-scraper
curl -s -O https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip
unzip -q ngrok-v3-stable-darwin-amd64.zip
rm ngrok-v3-stable-darwin-amd64.zip
chmod +x ngrok

# Step 2: Run Flask App (Terminal 1)
./venv/bin/python src/main.py

# Step 3: Run ngrok (Terminal 2)
./ngrok http 5001

# Step 4: Copy the https:// URL from ngrok output
# Example: https://8abc123def.ngrok.io
```

**Works on:**
- ✅ Your computer
- ✅ Friends on home WiFi
- ✅ Friends on mobile data (4G/5G)
- ✅ Friends on any other WiFi
- ✅ Friends anywhere in the world

**Uses:** No extra data/battery

---

## 🎯 Comparison

| Feature | Home WiFi | Hotspot | ngrok |
|---------|-----------|---------|-------|
| Setup Time | 0 min | 1 min | 5 min |
| Works on home WiFi | ✅ | ✅ | ✅ |
| Works on mobile data | ❌ | ✅* | ✅ |
| Works on other WiFi | ❌ | ❌ | ✅ |
| Worldwide access | ❌ | ❌ | ✅ |
| Free | ✅ | ✅ | ✅ |
| Uses extra data | ❌ | ✅ | ❌ |
| Uses phone battery | ❌ | ✅ | ❌ |
| Easy setup | ✅ | ✅ | ✅ |

*Hotspot works on mobile data IF friend uses your phone's hotspot

---

## 📱 What Friends See

### Accessing on Any Device:

**iPhone/iPad:**
1. Open WhatsApp message with link
2. Tap link → Opens Safari
3. Bookmark for quick access
4. Auto-updates every 30 seconds

**Android:**
1. Open WhatsApp message with link
2. Tap link → Opens Chrome
3. Bookmark for quick access
4. Auto-updates every 30 seconds

**Desktop/Laptop:**
1. Click link
2. Opens in browser
3. Bookmark for quick access
4. Auto-updates every 30 seconds

---

## 🎟️ When Tickets Release

### You (Computer Terminal):
```
[2026-03-24 14:32:15] RCB vs SRH - Tickets Available: True
📱 Sending SMS notifications...
SMS Result: Success
```

### Your Friends (See on Screen):
```
🎉 TICKETS AVAILABLE!
Match: RCB vs SRH
Status: Available Now

[Check Now Button]
```

Color changes to GREEN ✅

---

## 📊 System Architecture

```
RCB Shop Website
    ↓
Flask App (Your Computer)
    • Checks every 60 seconds
    • Filters for RCB vs SRH
    • Sends SMS alerts
    ↓
3 Ways to Access:
  1. Home WiFi: http://192.168.1.105:5001
  2. Hotspot: http://192.168.1.105:5001 (via hotspot)
  3. ngrok: https://xxxx.ngrok.io (works ANYWHERE)
    ↓
Friends' Phones
    • See live status
    • Auto-refresh every 30 seconds
    • Get notifications
```

---

## 🔧 File Guide

| File | Purpose |
|------|---------|
| `src/main.py` | Main Flask app |
| `config.py` | Settings (URL, match, SMS) |
| `src/scrapers/rcb_scraper.py` | Website parser |
| `src/utils/sms_notifier.py` | SMS notifications |
| `templates/index.html` | Web UI |
| `ANY_WIFI_SETUP.md` | Setup ANY WiFi (ngrok) |
| `WHATSAPP_SHARING_GUIDE.md` | Share on WhatsApp |
| `QUICK_NGROK_REFERENCE.txt` | Quick reference |

---

## 🚀 Quick Start Paths

### Just Want Home WiFi?
```bash
cd /Users/dhanu/ticket-availability-scraper
./venv/bin/python src/main.py

Share: http://192.168.1.105:5001
```

### Want to Support Mobile Data?
```bash
# Terminal 1
cd /Users/dhanu/ticket-availability-scraper
./venv/bin/python src/main.py

# Terminal 2
cd /Users/dhanu/ticket-availability-scraper
./ngrok http 5001

Share: https://xxxx.ngrok.io (get from Terminal 2)
```

### Want SMS Notifications Too?
```bash
# Edit config.py
TWILIO_ACCOUNT_SID = 'your_sid'
TWILIO_AUTH_TOKEN = 'your_token'
TWILIO_PHONE_NUMBER = 'your_number'
NOTIFY_PHONE_NUMBERS = ['+919876543210']

# Then run Flask app
./venv/bin/python src/main.py
```

---

## ✅ Verification Checklist

- [x] Flask app running
- [x] RCB shop configured
- [x] Match filter: RCB vs SRH
- [x] Background checker active (60 seconds)
- [x] Web auto-refresh (30 seconds)
- [x] Mobile-responsive UI
- [x] Can share on home WiFi
- [ ] ngrok setup (optional but recommended)
- [ ] SMS configured (optional)

---

## 📞 Support

### "Can't access from mobile"
→ Use ngrok for ANY WiFi access

### "What's my ngrok URL?"
→ Check Terminal 2 output when running `./ngrok http 5001`

### "URL keeps changing"
→ That's normal - changes on restart (get new URL from Terminal)

### "Want fixed URL?"
→ Sign up at ngrok.com for free account, then use custom domain

### "SMS not working?"
→ Get Twilio credentials from twilio.com/try-twilio

---

## 🎯 Final Recommendations

**Best Setup:**
1. ✅ Flask app running 24/7
2. ✅ ngrok running whenever sharing (5 min setup)
3. ✅ SMS configured (optional, takes 10 min)
4. ✅ Share ngrok link on WhatsApp

**Why?**
- Works for ANYONE on ANY network
- No WiFi connection required
- Mobile data works
- Worldwide access
- Instant notifications

---

## 🎉 You're All Set!

Your ticket tracker is:
- ✅ Live and monitoring
- ✅ Real-time checking (60 seconds)
- ✅ Mobile-friendly UI
- ✅ Shareable links
- ✅ SMS-ready
- ✅ Production-ready

**Ready to catch those RCB vs SRH tickets!** 🏏🎟️

For ngrok setup, just follow the instructions in:
→ `ANY_WIFI_SETUP.md`

