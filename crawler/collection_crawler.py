import requests
from bs4 import BeautifulSoup
import time
import logging
from config.settings import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CollectionCrawler:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': Config.USER_AGENT
        })
    
    def fetch_collection_page(self, collection_url):
        """Collection page ka HTML fetch karta hai"""
        try:
            logger.info(f"Fetching collection: {collection_url}")
            response = self.session.get(
                collection_url, 
                timeout=Config.TIMEOUT
            )
            response.raise_for_status()
            return response.text
        except Exception as e:
            logger.error(f"Error fetching {collection_url}: {e}")
            return None
    
    def extract_song_links(self, html_content, base_url):
        """HTML se song links extract karta hai"""
        soup = BeautifulSoup(html_content, 'html.parser')
        song_links = []
        
        # Internet Archive specific selector
        # Ye adjust karna padega actual page structure ke according
        items = soup.find_all('div', class_='item-ia')
        
        for item in items:
            link_tag = item.find('a', class_='stealth')
            if link_tag and 'href' in link_tag.attrs:
                full_url = base_url + link_tag['href']
                song_links.append(full_url)
        
        # Remove duplicates
        song_links = list(set(song_links))
        logger.info(f"Found {len(song_links)} unique song links")
        return song_links
    
    def crawl_collection(self, collection_data):
        """Ek collection ko fully crawl karta hai"""
        collection_url = collection_data['url']
        
        # Fetch collection page
        html = self.fetch_collection_page(collection_url)
        if not html:
            return []
        
        # Extract song links
        song_links = self.extract_song_links(html, Config.ARCHIVE_BASE)
        
        # Polite delay
        time.sleep(Config.REQUEST_DELAY)
        
        return song_links