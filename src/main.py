from flask import Flask, render_template, flash, jsonify
from scrapers.rcb_scraper import RCBScraper
from scrapers.instagram_scraper import InstagramScraper
from blog.routes import blog_bp
from utils.sms_notifier import SMSNotifier
import sys
import os
# Add parent directory to path to import config
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import Config
import threading
import time
import socket

# Set up the correct template folder path
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
app = Flask(__name__, template_folder=template_dir)
app.config.from_object(Config)

# Initialize the scrapers
rcb_scraper = RCBScraper(Config.TICKET_SCRAPER_URL)
instagram_scraper = InstagramScraper('rcb')

# Initialize SMS notifier
sms_notifier = SMSNotifier()

# Global variable to track notification status
notification_status = {
    'last_availability': None,
    'tickets_available': False,
    'last_check': None,
    'notification_sent': False
}

def get_local_ip():
    """Get the local IP address of the computer"""
    try:
        # Connect to a remote server to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        print(f"Error getting IP: {e}")
        return "localhost"

# Setup blog routes
app.register_blueprint(blog_bp)

@app.route('/')
def home():
    return render_template('index.html', 
                         tickets_available=notification_status['tickets_available'],
                         last_check=notification_status['last_check'])

@app.route('/check-tickets')
def check_tickets():
    """Check ticket availability and return status"""
    try:
        # Try to fetch real availability
        try:
            availability = rcb_scraper.check_availability()
            is_demo = False
        except Exception as scraper_error:
            # If scraper fails, show no tickets
            print(f"Scraper error: {scraper_error}")
            availability = []
            is_demo = True

        # Filter for RCB vs SRH match only
        rcb_vs_srh = [
            item for item in availability
            if Config.MATCH_TO_MONITOR.upper() in str(item).upper()
        ]

        # Check if tickets are available for RCB vs SRH
        tickets_available = len(rcb_vs_srh) > 0 and any('available' in str(item).lower() for item in rcb_vs_srh)

        # Update notification status
        notification_status['tickets_available'] = tickets_available
        notification_status['last_availability'] = rcb_vs_srh if rcb_vs_srh else availability
        notification_status['last_check'] = time.strftime('%Y-%m-%d %H:%M:%S')

        # Send SMS notification if tickets are available and we haven't sent one yet
        if tickets_available and not notification_status['notification_sent']:
            print("🔔🎉 TICKETS FOUND! 🔔🎉")
            print("📱 Sending SMS notifications to friends...")
            import os
            os.system('afplay /System/Library/Sounds/Glass.aiff')  # macOS bell
            sms_result = sms_notifier.send_ticket_alert(rcb_vs_srh)
            notification_status['notification_sent'] = True
            print(f"SMS Result: {sms_result}")
        
        # Reset flag if no tickets available
        if not tickets_available:
            notification_status['notification_sent'] = False

        if tickets_available:
            message = f"🎉 {Config.MATCH_TO_MONITOR} Tickets are now available! Check them out now!"
        else:
            message = f"❌ {Config.MATCH_TO_MONITOR} - No tickets available at the moment. Check back soon!"

        return jsonify({
            'success': True,
            'tickets_available': tickets_available,
            'availability': rcb_vs_srh if rcb_vs_srh else availability,
            'message': message,
            'timestamp': notification_status['last_check'],
            'is_demo': is_demo,
            'match': Config.MATCH_TO_MONITOR
        })
    except Exception as e:
        print(f"Unexpected error: {e}")
        # Even on error, return no tickets (not demo data)
        return jsonify({
            'success': True,
            'tickets_available': False,
            'availability': [],
            'message': f'❌ Unable to check {Config.MATCH_TO_MONITOR} tickets. Please try again later.',
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'is_demo': False,
            'match': Config.MATCH_TO_MONITOR
        })

@app.route('/test-notification')
def test_notification():
    """Test endpoint to simulate tickets becoming available"""
    # Simulate tickets becoming available
    test_availability = [f"{Config.MATCH_TO_MONITOR} - Tickets Available - Test Mode"]

    # Update notification status to simulate unavailable first
    notification_status['tickets_available'] = True
    notification_status['last_availability'] = test_availability
    notification_status['last_check'] = time.strftime('%Y-%m-%d %H:%M:%S')
    notification_status['notification_sent'] = False  # Reset to allow notification

    return jsonify({
        'success': True,
        'tickets_available': True,
        'message': f'🎉 TEST MODE: {Config.MATCH_TO_MONITOR} Tickets are now available!',
        'availability': test_availability,
        'timestamp': notification_status['last_check']
    })

@app.route('/status')
def status():
    """Get current notification status"""
    return jsonify({
        'tickets_available': notification_status['tickets_available'],
        'last_check': notification_status['last_check'],
        'last_availability': notification_status['last_availability']
    })

def background_checker():
    """Background thread to continuously check for ticket availability"""
    while True:
        try:
            try:
                availability = rcb_scraper.check_availability()
            except Exception as e:
                # When scraper fails, show no tickets (not demo data)
                availability = []
            
            # Filter for RCB vs SRH match only
            rcb_vs_srh = [
                item for item in availability 
                if Config.MATCH_TO_MONITOR.upper() in str(item).upper()
            ]
            
            tickets_available = len(rcb_vs_srh) > 0 and any('available' in str(item).lower() for item in rcb_vs_srh)
            
            # Update status
            notification_status['tickets_available'] = tickets_available
            notification_status['last_availability'] = rcb_vs_srh if rcb_vs_srh else availability
            notification_status['last_check'] = time.strftime('%Y-%m-%d %H:%M:%S')
            
            # Send SMS notification if tickets are available and we haven't sent one yet
            if tickets_available and not notification_status['notification_sent']:
                print("🔔🎉 TICKETS FOUND! 🔔🎉")
                print("📱 [Background] Sending SMS notifications for RCB vs SRH...")
                import os
                os.system('afplay /System/Library/Sounds/Glass.aiff')  # macOS bell
                sms_result = sms_notifier.send_ticket_alert(rcb_vs_srh)
                notification_status['notification_sent'] = True
                print(f"[Background] SMS Result: {sms_result}")
            
            # Reset flag if no tickets available
            if not tickets_available:
                notification_status['notification_sent'] = False
            
            print(f"[{notification_status['last_check']}] {Config.MATCH_TO_MONITOR} - Tickets Available: {tickets_available}")
        except Exception as e:
            print(f"Error in background checker: {e}")
        
        # Wait for the configured interval before checking again
        time.sleep(Config.SCRAPE_INTERVAL)

if __name__ == '__main__':
    # Start background checker thread
    checker_thread = threading.Thread(target=background_checker, daemon=True)
    checker_thread.start()
    
    # Get local IP address
    local_ip = get_local_ip()
    port = 5001  # Use 5001 to avoid AirPlay Receiver conflict on macOS
    
    # Display startup information
    print("\n" + "="*70)
    print("🎟️  TICKET AVAILABILITY SCRAPER")
    print("="*70)
    print("\n📱 SHARE THIS LINK WITH YOUR FRIENDS:\n")
    print(f"    🔗 http://{local_ip}:{port}")
    print("\n📌 Other ways to access:")
    print(f"    • From this computer:  http://localhost:{port}")
    print(f"    • From this network:   http://{local_ip}:{port}")
    print(f"    • Your IP Address:     {local_ip}")
    print("\n⚠️  Make sure your friends are on the SAME WiFi network!")
    print("="*70 + "\n")
    
    # Run on 0.0.0.0 to allow access from other devices on the network
    app.run(host='0.0.0.0', port=port, debug=False)