# Configuration settings for the ticket availability scraper application

class Config:
    DEBUG = True  # Set to False in production
    DATABASE_URI = 'sqlite:///tickets.db'  # Database connection string
    TICKET_SCRAPER_URL = 'https://shop.royalchallengers.com/ticket'  # URL for RCB ticket availability
    INSTAGRAM_PAGE = 'https://www.instagram.com/rcb'  # Instagram page URL
    SCRAPE_INTERVAL = 30  # Interval in seconds for scraping ticket availability
    SECRET_KEY = 'your_secret_key_here'  # Secret key for session management and CSRF protection
    
    # Match to monitor
    MATCH_TO_MONITOR = 'RCB vs SRH'  # The specific match to look for
    
    # SMS Notification Settings (for Twilio)
    # Get these from https://www.twilio.com/try-twilio
    TWILIO_ACCOUNT_SID = 'ACxxxxxxxxxxxxxxxxxxxxxxxxxx'  # Replace with your Account SID
    TWILIO_AUTH_TOKEN = 'your_auth_token_here'  # Replace with your Auth Token
    TWILIO_PHONE_NUMBER = '+1234567890'  # Replace with your Twilio phone number
    
    # Your phone numbers to notify (add your mobile number here)
    NOTIFY_PHONE_NUMBERS = [
        '+919876543210',  # Replace with your mobile number (India format: +91XXXXXXXXXX)
        # Add more numbers for friends if needed
    ]