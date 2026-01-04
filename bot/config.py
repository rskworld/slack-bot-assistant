"""
Slack Bot Assistant - Configuration
Developer: Molla Samser (Founder, RSK World)
Design & Testing: Rima Khatun
Website: https://rskworld.in
Contact: hello@rskworld.in | +91 93305 39277
Year: 2026
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Centralized configuration management"""
    
    # Slack API Configuration
    SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN", "")
    SLACK_SIGNING_SECRET = os.environ.get("SLACK_SIGNING_SECRET", "")
    SLACK_APP_TOKEN = os.environ.get("SLACK_APP_TOKEN", "")
    
    # Database Configuration
    DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///bot_data.db")
    
    # External API Keys (optional)
    OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")
    GOOGLE_TRANSLATE_API_KEY = os.environ.get("GOOGLE_TRANSLATE_API_KEY", "")
    
    # Bot Settings
    DEFAULT_PERSONALITY = "Professional"
    DEFAULT_LANGUAGE = "English"
    SUPPORTED_LANGUAGES = ["English", "Hindi", "Spanish", "French", "German"]
    SUPPORTED_PERSONALITIES = ["Professional", "Casual", "Technical", "Friendly", "Formal"]
    
    # Feature Flags
    ENABLE_DATABASE = True
    ENABLE_SCHEDULING = True
    ENABLE_FILE_HANDLING = True
    ENABLE_WEATHER = bool(os.environ.get("OPENWEATHER_API_KEY", ""))
    ENABLE_TRANSLATION = bool(os.environ.get("GOOGLE_TRANSLATE_API_KEY", ""))
    
    # Logging
    LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
    LOG_FILE = os.environ.get("LOG_FILE", "bot.log")
    
    # Reminder Settings
    REMINDER_CHECK_INTERVAL = 60  # seconds
    MAX_REMINDERS_PER_USER = 50
    
    # Meeting Summary Settings
    MEETING_SUMMARY_MESSAGE_COUNT = 50  # Number of recent messages to analyze
    
    # Channel Management
    AUTO_ARCHIVE_INACTIVE_DAYS = 90
    MIN_CHANNEL_MEMBERS = 2

