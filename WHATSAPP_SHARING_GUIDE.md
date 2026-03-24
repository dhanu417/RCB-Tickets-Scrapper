# 📱 Share Ticket Tracker on WhatsApp

## ✅ YES! It Works on Other Mobiles via WhatsApp

Your friends can access the ticket tracker **from ANY phone** (Android/iPhone) by simply clicking the link you share.

---

## 🔗 What to Share on WhatsApp

Copy and paste this link to your WhatsApp group or individual chats:

```
http://192.168.1.105:5001
```

Or with a message:

```
🎟️ RCB vs SRH Ticket Tracker

Click here to check tickets live:
http://192.168.1.105:5001

📌 Make sure you're on the SAME WiFi network!
📲 Link works on mobile, tablet, and desktop
```

---

## ⚙️ How to Get Your IP Address (If Different)

Your current IP: **192.168.1.105**

If you restart the app, check the terminal for:
```
🔗 http://YOUR.IP.HERE:5001
```

**Or run this command:**
```bash
cd /Users/dhanu/ticket-availability-scraper
./venv/bin/python src/main.py
```

The IP will be shown in the startup message.

---

## 📱 How Friends Access on Mobile

### For iPhone:
1. Open WhatsApp message with the link
2. **Long press** the link → "Open Link"
3. Page opens in Safari
4. Bookmark it for quick access
5. Updates every 30 seconds automatically

### For Android:
1. Open WhatsApp message with the link
2. **Tap** the link
3. Chrome (or default browser) opens
4. Bookmark it for quick access
5. Updates every 30 seconds automatically

---

## ✅ What Friends Will See

When they open the link on their phone:

```
🎟️ TICKET AVAILABILITY TRACKER
=========================================

📊 Status: NO TICKETS AVAILABLE

When RCB vs SRH Tickets Release:
✅ Status turns GREEN
✅ Shows "TICKETS AVAILABLE"  
✅ Shows ticket details
✅ Button: "Check Now" for manual refresh

🔄 Auto-updates every 30 seconds
🎯 Match: RCB vs SRH Only
```

---

## 🛡️ Requirements for Friends

### ✅ MUST HAVE:
- Same WiFi network as your computer
- Mobile phone (Android/iPhone)
- Web browser (Chrome, Safari, etc.)

### ❌ DON'T NEED:
- App installation
- Password
- Phone number
- Any accounts

---

## 🌐 Mobile-Friendly Features

✅ **Responsive Design** - Works on all screen sizes  
✅ **Touch-Optimized** - Buttons easy to tap  
✅ **Auto-Refresh** - Every 30 seconds  
✅ **Manual Check** - "Check Now" button always available  
✅ **Status Colors** - Green (available) / Red (no tickets)  
✅ **Works Offline** - Cached data loads if network glitches  

---

## 📲 Real-Time Notifications

When RCB vs SRH tickets release:

**On Your Computer:**
- ✅ Terminal shows: "Tickets Available: True"
- ✅ SMS sent to your phone (if Twilio configured)

**On Friends' Phones:**
- ✅ Website shows GREEN: "TICKETS AVAILABLE"
- ✅ They tap "Check Now" to see details
- ✅ Auto-updates every 30 seconds

---

## 🎯 Example WhatsApp Message

```
Hey! 🎟️

Join our RCB ticket tracker group:
http://192.168.1.105:5001

Features:
📊 Live ticket availability
🎯 RCB vs SRH matches only
📱 Works on any phone
🔄 Updates every 30 seconds

Just click the link (same WiFi needed)
You'll know instantly when tickets release! 🚀
```

---

## 🚨 Common Issues & Solutions

### "Can't reach website" or "Page not loading"

**Issue:** Friend is on different WiFi network

**Solution:** 
- Make sure your computer is connected to WiFi
- Make sure friend is on the **SAME WiFi network**
- Both should see the same WiFi name

**Test:** Both run this to check WiFi:
- iPhone: Settings → WiFi → Check network name
- Android: Settings → WiFi → Check network name
- Should be identical (e.g., "Airtel", "JioFiber", "Home-WiFi")

### "Site can't be reached" 

**Troubleshooting:**
1. Check if your computer is still on WiFi
2. Check if Flask app is still running
3. Get your new IP: Run `./venv/bin/python src/main.py`
4. Share new IP with friends

### "Website works but no updates"

**Troubleshooting:**
1. On phone: Refresh page (pull down or swipe refresh)
2. Clear browser cache
3. Try in private/incognito mode
4. Restart Flask app on your computer

---

## 🔄 How It Works Behind the Scenes

**Your Computer (Running Flask App):**
```
Runs 24/7 → Checks RCB shop every 60 seconds → 
Detects "RCB vs SRH - Available" → 
Sends SMS to you → Updates website status
```

**Friend's Phone (Viewing Link):**
```
Opens http://192.168.1.105:5001 → 
Gets live status from your computer → 
Auto-refreshes every 30 seconds → 
Sees GREEN alert when tickets release
```

---

## ✅ Currently Active

**Your Setup:**
- ✅ App running: http://192.168.1.105:5001
- ✅ Match filter: RCB vs SRH
- ✅ Check interval: 60 seconds
- ✅ Web auto-refresh: 30 seconds
- ✅ Checking website: https://shop.royalchallengers.com/ticket

**Friends Currently Connected:**
- ✅ IP 192.168.1.152 accessing (shown in logs)

---

## 🎟️ TL;DR - Quick Share

**Just share this with friends on WhatsApp:**

```
🎟️ RCB Ticket Tracker Live
Click: http://192.168.1.105:5001
(Must be on same WiFi as my computer)
```

**That's it!** They'll see:
- Live ticket status
- Auto-updates every 30 seconds
- GREEN notification when tickets release
- Works on any phone/device

---

## 🚀 All Set!

Your ticket tracker is now:
✅ Mobile-friendly  
✅ Shareable on WhatsApp  
✅ Works on any device (Android/iPhone)  
✅ Updates in real-time  
✅ Ready for group sharing  

**Go share the link with your cricket buddies!** 🏏

