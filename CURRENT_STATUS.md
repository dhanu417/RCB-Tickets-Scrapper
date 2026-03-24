# 🎟️ Ticket Availability Scraper - Current Status

## ✅ Match-Specific Filtering Active

Your ticket scraper is now **specifically monitoring for: RCB vs SRH**

### System Status
- **App Running**: ✅ http://192.168.1.105:5001
- **Match Filter**: ✅ RCB vs SRH only
- **Background Checker**: ✅ Running (60-second intervals)
- **Web Notifications**: ✅ Real-time UI updates (30-second intervals)
- **SMS Notifications**: 🔶 Framework ready (needs Twilio credentials)

### What This Means

**Before:** The system would notify for ANY available tickets
**Now:** The system will ONLY notify when **RCB vs SRH tickets become available**

### Log Example
```
[2026-03-24 13:04:28] RCB vs SRH - Tickets Available: False
[2026-03-24 13:05:28] RCB vs SRH - Tickets Available: False
[2026-03-24 13:06:28] RCB vs SRH - Tickets Available: True  ← SMS sent here!
```

### Access Links

**Share with friends (same WiFi):**
- 🔗 http://192.168.1.105:5001

**Local access:**
- 🔗 http://localhost:5001

### Next Steps

1. **To Configure SMS Notifications:**
   - Get free Twilio credits from: https://www.twilio.com/try-twilio
   - Update these in `config.py`:
     ```python
     TWILIO_ACCOUNT_SID = 'your_real_sid_here'
     TWILIO_AUTH_TOKEN = 'your_real_token_here'
     TWILIO_PHONE_NUMBER = 'your_twilio_number_here'
     NOTIFY_PHONE_NUMBERS = ['+91XXXXXXXXXX']  # Your mobile number
     ```
   - Restart the app

2. **To Monitor Different Match:**
   - Open `config.py`
   - Change: `MATCH_TO_MONITOR = 'RCB vs SRH'`
   - To: `MATCH_TO_MONITOR = 'new match name'`
   - Restart the app

### Features

✅ **Real-time Web Notifications** - See tickets instantly  
✅ **30-second Auto-Check** - Frontend refreshes every 30 seconds  
✅ **60-second Background Check** - Backend checks every 60 seconds  
✅ **One SMS Per Release** - Prevents notification spam  
✅ **Multi-device Access** - Friends can join from same WiFi  
✅ **Blog Section** - Latest cricket updates  
✅ **Graceful Error Handling** - Shows "no tickets" when URL unreachable  

### How to Stop

Press `Ctrl+C` in the terminal to stop the app

### How to Restart

```bash
cd /Users/dhanu/ticket-availability-scraper
./venv/bin/python src/main.py
```

---

**Note:** The system is currently checking a demo URL (rcbwebsite.com/tickets) which is unreachable. Once you have a real ticket URL, update `TICKET_SCRAPER_URL` in `config.py`.
