import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Crawling Settings
    REQUEST_DELAY = 2  # seconds between requests
    MAX_RETRIES = 3
    TIMEOUT = 10
    
    # User Agent (polite crawling)
    USER_AGENT = "MusicRecommendationBot/1.0 (Educational Project)"
    
    # Database Settings
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", 27017))
    DB_NAME = os.getenv("DB_NAME", "music_db")
    
    # Internet Archive Base URL
    ARCHIVE_BASE = "https://archive.org"
    
    # Collection URLs (tumhare choose kiye hue)
    COLLECTIONS = [
        "/details/relaxingmusic",
        "/details/instrumentalmusic",
        "/details/ambientmusic"
    ]