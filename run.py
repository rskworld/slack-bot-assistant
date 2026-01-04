#!/usr/bin/env python3
"""
Slack Bot Assistant - Main Entry Point
Developer: Molla Samser (Founder, RSK World)
Design & Testing: Rima Khatun
Website: https://rskworld.in
Contact: hello@rskworld.in | +91 93305 39277
Year: 2026
"""

import sys
import os

# Add bot directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'bot'))

from bot.app import app
from bot.config import Config
from slack_bolt.adapter.socket_mode import SocketModeHandler

def main():
    """Main entry point for the Slack Bot Assistant"""
    print("=" * 60)
    print("🚀 Slack Bot Assistant - Advanced Edition")
    print("=" * 60)
    print(f"\n📊 Configuration Status:")
    print(f"   Database: {'✅ Enabled' if Config.ENABLE_DATABASE else '❌ Disabled'}")
    print(f"   Scheduling: {'✅ Enabled' if Config.ENABLE_SCHEDULING else '❌ Disabled'}")
    print(f"   Weather API: {'✅ Enabled' if Config.ENABLE_WEATHER else '❌ Disabled'}")
    print(f"   Translation: {'✅ Enabled' if Config.ENABLE_TRANSLATION else '❌ Disabled'}")
    print(f"   File Handling: {'✅ Enabled' if Config.ENABLE_FILE_HANDLING else '❌ Disabled'}")
    print("=" * 60)
    
    # Check required configuration
    if not Config.SLACK_BOT_TOKEN:
        print("\n❌ ERROR: SLACK_BOT_TOKEN is not set!")
        print("   Please set SLACK_BOT_TOKEN in your .env file or environment variables.")
        sys.exit(1)
    
    if not Config.SLACK_SIGNING_SECRET:
        print("\n❌ ERROR: SLACK_SIGNING_SECRET is not set!")
        print("   Please set SLACK_SIGNING_SECRET in your .env file or environment variables.")
        sys.exit(1)
    
    if not Config.SLACK_APP_TOKEN:
        print("\n❌ ERROR: SLACK_APP_TOKEN is not set!")
        print("   Please set SLACK_APP_TOKEN in your .env file or environment variables.")
        print("   Socket Mode requires an App-Level Token.")
        sys.exit(1)
    
    print("\n✅ All required configuration found!")
    print("\n🔄 Starting bot...\n")
    
    try:
        # Start the app using Socket Mode
        handler = SocketModeHandler(app, Config.SLACK_APP_TOKEN)
        handler.start()
        print("✅ Bot is running and listening for events...")
        print("   Press Ctrl+C to stop the bot.\n")
    except KeyboardInterrupt:
        print("\n\n👋 Bot stopped by user. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting bot: {e}")
        print("\n💡 Troubleshooting:")
        print("   1. Check that all tokens are correct")
        print("   2. Verify Socket Mode is enabled in your Slack app settings")
        print("   3. Ensure your app is installed to your workspace")
        print("   4. Check the logs for more details")
        sys.exit(1)

if __name__ == "__main__":
    main()

