"""SMS Notification utility using Twilio"""
import sys
import os
# Add parent directory to path to import config
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from config import Config

class SMSNotifier:
    """Handle SMS notifications for ticket availability"""
    
    def __init__(self):
        """Initialize SMS notifier with Twilio credentials"""
        try:
            from twilio.rest import Client
            self.client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)
            self.twilio_available = True
        except ImportError:
            print("⚠️  Twilio not installed. SMS notifications disabled.")
            print("   Install it with: pip install twilio")
            self.twilio_available = False
        except Exception as e:
            print(f"⚠️  Twilio setup failed: {e}")
            self.twilio_available = False
    
    def send_notification(self, message, phone_numbers=None):
        """
        Send SMS notification to friends
        
        Args:
            message (str): The notification message
            phone_numbers (list): List of phone numbers to notify (uses config if None)
        
        Returns:
            dict: Status of notifications sent
        """
        if not self.twilio_available:
            print("❌ SMS notifications unavailable. Skipping...")
            return {'success': False, 'reason': 'Twilio not available'}
        
        if phone_numbers is None:
            phone_numbers = Config.NOTIFY_PHONE_NUMBERS
        
        if not phone_numbers:
            return {'success': False, 'reason': 'No phone numbers configured'}
        
        results = {
            'success': True,
            'sent_to': [],
            'failed': []
        }
        
        try:
            for phone_number in phone_numbers:
                try:
                    sms = self.client.messages.create(
                        body=message,
                        from_=Config.TWILIO_PHONE_NUMBER,
                        to=phone_number
                    )
                    results['sent_to'].append({
                        'phone': phone_number,
                        'sid': sms.sid,
                        'status': sms.status
                    })
                    print(f"✅ SMS sent to {phone_number}")
                except Exception as e:
                    results['failed'].append({
                        'phone': phone_number,
                        'error': str(e)
                    })
                    print(f"❌ Failed to send SMS to {phone_number}: {e}")
        
        except Exception as e:
            results['success'] = False
            results['error'] = str(e)
            print(f"❌ Error sending notifications: {e}")
        
        return results
    
    def send_ticket_alert(self, availability_details):
        """
        Send ticket availability alert to all friends
        
        Args:
            availability_details (list): List of available tickets
        
        Returns:
            dict: Notification results
        """
        ticket_list = "\n".join(availability_details[:3])  # Limit to 3 items for SMS length
        
        message = f"""🎉 TICKETS AVAILABLE!

{ticket_list}

Check now at: http://127.0.0.1:5000

Sent by: Ticket Availability Scraper"""
        
        return self.send_notification(message)
