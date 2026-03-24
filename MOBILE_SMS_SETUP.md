# 📱 SMS NOTIFICATION SETUP - Quick Guide

## For India Users 🇮🇳

### Your Setup (Example)
```python
# SMS Notification Settings (for Twilio)
TWILIO_ACCOUNT_SID = 'AC1234567890abcdefghijklmnopqrst'  # Your Twilio Account SID
TWILIO_AUTH_TOKEN = 'abcd1234efgh5678ijkl9012mnop3456'  # Your Twilio Auth Token
TWILIO_PHONE_NUMBER = '+14155552671'  # Your Twilio phone number (from Twilio)

# Your mobile number to notify
NOTIFY_PHONE_NUMBERS = [
    '+919876543210',  # Your mobile number
]
```

## How to Get Twilio Credentials

### 1️⃣ Create Account
- Visit: https://www.twilio.com/try-twilio
- Enter your email and phone number
- Verify your phone number (you'll get an SMS code)

### 2️⃣ Get Your Credentials
After login, go to:
- Dashboard → Account SID (copy this)
- Dashboard → Auth Token (copy this)

### 3️⃣ Get Twilio Phone Number
In Twilio Console:
- Click "Get a Twilio Phone Number"
- Select country (will give you a US number)
- This is your TWILIO_PHONE_NUMBER

### 4️⃣ Add Your Mobile Number
In your `config.py`:
```python
NOTIFY_PHONE_NUMBERS = [
    '+919876543210',  # Replace with your number
]
```

## Format Your Phone Number

### India 🇮🇳
Your number: `9876543210`
→ Add as: `+919876543210`

### USA 🇺🇸
Your number: `2025551234`
→ Add as: `+12025551234`

### UK 🇬🇧
Your number: `2012345678`
→ Add as: `+442012345678`

## Installation Steps

### 1. Install Twilio
```bash
cd /Users/dhanu/ticket-availability-scraper
pip install twilio
```

### 2. Update config.py
Edit: `/Users/dhanu/ticket-availability-scraper/config.py`

Replace:
```python
TWILIO_ACCOUNT_SID = 'your_twilio_account_sid'
TWILIO_AUTH_TOKEN = 'your_twilio_auth_token'
TWILIO_PHONE_NUMBER = '+1234567890'
NOTIFY_PHONE_NUMBERS = [
    '+91XXXXXXXXXX',
]
```

With your actual credentials!

### 3. Restart App
```bash
pkill -f "python src/main.py"
cd /Users/dhanu/ticket-availability-scraper
/Users/dhanu/ticket-availability-scraper/venv/bin/python src/main.py
```

### 4. When Tickets Available
- ✅ You'll get SMS automatically
- 📱 Shows available ticket details
- 🔗 Includes link to check them

## Free Twilio Tier

✅ Free account: $15 credit
✅ Enough for testing: ~30 SMS
✅ Test with verified numbers
💳 Upgrade for unlimited

## Troubleshooting

**Issue: "Twilio not installed"**
```bash
pip install twilio
# Then restart the app
```

**Issue: SMS not received**
- ✅ Check phone number format: `+91XXXXXXXXXX`
- ✅ Verify credentials are correct
- ✅ Check Twilio account has balance
- ✅ Review Twilio logs: https://console.twilio.com/

**Issue: "Invalid credentials"**
- Copy credentials directly from Twilio dashboard
- No spaces or extra characters
- Don't share credentials!

## Example Notification

You'll receive:
```
🎉 TICKETS AVAILABLE!

Match 1: RCB vs CSK - Available
Match 2: RCB vs MI - Limited Seats
VIP Box Tickets - Available

Check now at: http://192.168.1.105:5001

Sent by: Ticket Availability Scraper
```

---

**Need help?** Check the SMS_SETUP.md file for more details!
