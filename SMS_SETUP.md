# 📱 SMS Notifications Setup Guide

## How to Enable SMS Notifications for Your Friends

### Step 1: Install Twilio
```bash
pip install twilio
```

### Step 2: Create a Twilio Account
1. Go to https://www.twilio.com/try-twilio
2. Sign up for a free account
3. You'll get:
   - **Account SID** - Your unique account identifier
   - **Auth Token** - Your authentication password
   - **Twilio Phone Number** - A number to send SMS from (e.g., +1234567890)

### Step 3: Update config.py
Open `/Users/dhanu/ticket-availability-scraper/config.py` and update:

```python
# SMS Notification Settings (for Twilio)
TWILIO_ACCOUNT_SID = 'ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'  # Your Account SID
TWILIO_AUTH_TOKEN = 'your_auth_token_here'  # Your Auth Token
TWILIO_PHONE_NUMBER = '+1234567890'  # Your Twilio phone number

# Friends' phone numbers to notify
NOTIFY_PHONE_NUMBERS = [
    '+919876543210',  # Friend 1 (India number)
    '+918765432109',  # Friend 2
    '+447911123456',  # Friend 3 (UK number)
]
```

### Step 4: Phone Number Format
Use **international format** with country code:
- 🇮🇳 India: `+91XXXXXXXXXX`
- 🇺🇸 USA: `+1XXXXXXXXXX`
- 🇬🇧 UK: `+44XXXXXXXXXX`
- 🇦🇺 Australia: `+61XXXXXXXXXX`

### How It Works

When tickets become available:
1. ✅ System detects tickets
2. 📱 Sends SMS to all friends in `NOTIFY_PHONE_NUMBERS`
3. 🔔 Friends get message like:
   ```
   🎉 TICKETS AVAILABLE!
   
   Match 1: RCB vs CSK - Available
   Match 2: RCB vs MI - Limited Seats
   
   Check now at: http://127.0.0.1:5000
   ```
4. 🔄 Notification only sent once until tickets sell out, then it resets

### SMS Message Example
```
🎉 TICKETS AVAILABLE!

Match 1: RCB vs CSK - Available
Match 2: RCB vs MI - Limited Seats
VIP Box Tickets - Available

Check now at: http://127.0.0.1:5000

Sent by: Ticket Availability Scraper
```

### Testing SMS (Optional)
To test without real credentials, the system will show:
```
⚠️  Twilio not installed. SMS notifications disabled.
```

Once you add Twilio credentials, it will start sending SMS automatically!

### Troubleshooting

**Issue: "Twilio not installed"**
```bash
pip install twilio
```

**Issue: "Invalid credentials"**
- Double-check Account SID and Auth Token from Twilio dashboard
- Make sure phone numbers are in correct format

**Issue: "SMS not received"**
- Verify phone numbers are correct
- Check Twilio account has credits/balance
- Review Twilio logs at https://console.twilio.com

### Twilio Free Tier
- ✅ Free trial account: 15 USD credit
- ✅ Enough for testing
- Verified numbers required for production
- Upgrade to paid plan for unlimited SMS

### Security Tips
- ✅ Never commit credentials to GitHub
- ✅ Use environment variables in production
- ✅ Keep Auth Token private
- ✅ Rotate credentials regularly

---

**Happy notifying! 🎉**
