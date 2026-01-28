import json
import logging
from crawler.collection_crawler import CollectionCrawler
from crawler.song_crawler import SongCrawler
from crawler.mood_mapper import MoodMapper
from crawler.database import MusicDatabase

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/crawler.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def main():
    logger.info("="*50)
    logger.info("Music Crawler Started")
    logger.info("="*50)
    
    # Initialize components
    collection_crawler = CollectionCrawler()
    song_crawler = SongCrawler()
    mood_mapper = MoodMapper()
    db = MusicDatabase()
    
    # Load collections
    with open('data/collections.json', 'r') as f:
        data = json.load(f)
    
    total_processed = 0
    
    # Process each collection
    for collection_data in data['collections']:
        logger.info(f"\n Processing Collection: {collection_data['name']}")
        
        # Step 1: Get all song links from collection
        song_links = collection_crawler.crawl_collection(collection_data)
        logger.info(f"Found {len(song_links)} songs in collection")
        
        # Step 2: Process each song
        for idx, song_url in enumerate(song_links, 1):
            logger.info(f"Processing song {idx}/{len(song_links)}")
            
            # Fetch song metadata
            metadata = song_crawler.crawl_song(song_url)
            
            if metadata:
                # Assign mood
                metadata['mood'] = mood_mapper.assign_mood(
                    metadata,
                    collection_data['default_mood']
                )
                
                # Add collection info
                metadata['collection'] = collection_data['name']
                metadata['genre'] = collection_data['genre']
                
                # Save to database
                db.save_song(metadata)
                total_processed += 1
    
    logger.info("="*50)
    logger.info(f"Crawling Complete! Total songs: {db.get_total_songs()}")
    logger.info("="*50)

if __name__ == "__main__":
    main()