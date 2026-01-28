from pymongo import MongoClient
from config.settings import Config
import logging

logger = logging.getLogger(__name__)

class MusicDatabase:
    def __init__(self):
        self.client = MongoClient(Config.DB_HOST, Config.DB_PORT)
        self.db = self.client[Config.DB_NAME]
        self.collection = self.db['songs']
        
        # Create index on source_url to avoid duplicates
        self.collection.create_index('source_url', unique=True)
    
    def save_song(self, song_data):
        """Song data database me save karta hai"""
        try:
            result = self.collection.update_one(
                {'source_url': song_data['source_url']},
                {'$set': song_data},
                upsert=True
            )
            
            if result.upserted_id:
                logger.info(f"New song added: {song_data['title']}")
            else:
                logger.info(f"Song updated: {song_data['title']}")
                
            return True
        except Exception as e:
            logger.error(f"Database error: {e}")
            return False
    
    def get_total_songs(self):
        """Total songs count"""
        return self.collection.count_documents({})