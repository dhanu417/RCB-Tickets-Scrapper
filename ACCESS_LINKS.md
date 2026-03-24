# 🎟️ Ticket Availability Scraper - Access Links

## 📱 SHARE THESE LINKS WITH YOUR FRIENDS

### **Main Application Link**
```
🔗 http://192.168.1.105:5001
```

### **Alternative Access**
```
🔗 http://localhost:5001  (from your computer only)
```

---

## 🌐 How Friends Can Access

1. **Make sure they're on the SAME WiFi network as you**
2. **Give them this link:** `http://192.168.1.105:5001`
3. **They can:**
   - ✅ Check ticket availability in real-time
   - ✅ See live status updates
   - ✅ Get notifications when tickets are available
   - ✅ View blog posts about the scraper

---

## 📍 IP Address & Network Info

- **Your Computer IP:** `192.168.1.105`
- **Port:** `5001`
- **Full URL:** `http://192.168.1.105:5001`

---

## 📋 What Friends Will See

### Home Page
- **Check Now** button - Manual ticket check
- **Enable Auto-Check** button - Auto check every 30 seconds
- **Live Status** - Shows if tickets are available
- **Notifications** - Green/Red alerts with ticket details

### Blog Page
- Information about the scraper
- How it works
- Getting started guide

---

## 🚀 Features

✅ Real-time ticket availability checking
✅ Auto-check every 30 seconds
✅ Mobile-friendly interface
✅ SMS notifications (when configured)
✅ Multiple users can access simultaneously
✅ Blog page with information

---

## ⚠️ Important Notes

1. **Same Network Required** - Friends must be on your WiFi
2. **App Running** - Keep your computer running and app active
3. **IP Address Changes** - If WiFi disconnects, IP might change
4. **SMS Setup** - See MOBILE_SMS_SETUP.md for SMS notifications

---

## 🔧 To Restart App

```bash
pkill -f "python src/main.py"
cd /Users/dhanu/ticket-availability-scraper
/Users/dhanu/ticket-availability-scraper/venv/bin/python src/main.py
```

The app will display the link on startup!

---

## 📞 SMS Setup (Optional)

To get SMS notifications:
1. Read: `MOBILE_SMS_SETUP.md`
2. Get Twilio account: https://www.twilio.com/try-twilio
3. Update `config.py` with credentials
4. Restart app

---

**Share `http://192.168.1.105:5001` with your friends!** 🎉
