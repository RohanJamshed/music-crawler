import requests
from bs4 import BeautifulSoup
import time
import logging
from config.settings import Config

logger = logging.getLogger(__name__)

class SongCrawler:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': Config.USER_AGENT
        })
    
    def fetch_song_page(self, song_url):
        """Individual song page fetch karta hai"""
        try:
            logger.info(f"Fetching song: {song_url}")
            response = self.session.get(song_url, timeout=Config.TIMEOUT)
            response.raise_for_status()
            return response.text
        except Exception as e:
            logger.error(f"Error fetching {song_url}: {e}")
            return None
    
    def extract_metadata(self, html_content, song_url):
        """Song page se metadata extract karta hai"""
        soup = BeautifulSoup(html_content, 'html.parser')
        
        metadata = {
            'source_url': song_url,
            'title': '',
            'artist': '',
            'collection': '',
            'description': '',
            'tags': [],
            'language': 'instrumental'
        }
        
        # Title extract karo
        title_tag = soup.find('h1', class_='item-title')
        if title_tag:
            metadata['title'] = title_tag.get_text(strip=True)
        
        # Artist/Uploader extract karo
        uploader_tag = soup.find('a', {'itemprop': 'author'})
        if uploader_tag:
            metadata['artist'] = uploader_tag.get_text(strip=True)
        
        # Description extract karo
        desc_tag = soup.find('div', class_='item-description')
        if desc_tag:
            metadata['description'] = desc_tag.get_text(strip=True)[:500]
        
        # Tags extract karo
        tag_elements = soup.find_all('a', class_='tag')
        metadata['tags'] = [tag.get_text(strip=True) for tag in tag_elements]
        
        return metadata
    
    def crawl_song(self, song_url):
        """Ek song ka complete data crawl karta hai"""
        html = self.fetch_song_page(song_url)
        if not html:
            return None
        
        metadata = self.extract_metadata(html, song_url)
        
        # Polite delay
        time.sleep(Config.REQUEST_DELAY)
        
        return metadata