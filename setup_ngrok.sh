#!/bin/bash

# Setup ngrok for public access
cd /Users/dhanu/ticket-availability-scraper

echo "🚀 Setting up ngrok for ANY WiFi access..."

# Download ngrok
if [ ! -f "ngrok" ]; then
    echo "📥 Downloading ngrok..."
    curl -s -O https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip
    unzip -q ngrok-v3-stable-darwin-amd64.zip
    rm ngrok-v3-stable-darwin-amd64.zip
    chmod +x ngrok
    echo "✅ ngrok downloaded and ready!"
else
    echo "✅ ngrok already installed"
fi

echo ""
echo "=========================================="
echo "📱 ngrok Setup Complete!"
echo "=========================================="
echo ""
echo "Your app is running on:"
echo "  🔗 Local:     http://localhost:5001"
echo "  🔗 Home WiFi: http://192.168.1.105:5001"
echo ""
echo "To make it work on ANY WiFi/Mobile Network:"
echo ""
echo "1. Keep your Flask app running in one terminal"
echo "2. Open ANOTHER terminal and run:"
echo "   ./ngrok http 5001"
echo ""
echo "3. Copy the https:// URL shown (looks like: https://xxxx.ngrok.io)"
echo "4. Share that link on WhatsApp - works ANYWHERE!"
echo ""
echo "=========================================="
