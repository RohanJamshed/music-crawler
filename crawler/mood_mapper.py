class MoodMapper:
    """
    Rule-based mood assignment
    Ye tumhara intelligent logic hai!
    """
    
    # Keyword to mood mapping
    MOOD_KEYWORDS = {
        'calm': ['relax', 'calm', 'peaceful', 'ambient', 'meditation', 'sleep'],
        'sad': ['sad', 'melancholy', 'emotional', 'crying', 'heartbreak'],
        'happy': ['happy', 'joyful', 'upbeat', 'cheerful', 'dance', 'party'],
        'angry': ['angry', 'aggressive', 'intense', 'rage', 'metal'],
        'neutral': ['instrumental', 'background', 'study', 'work']
    }
    
    @staticmethod
    def assign_mood(metadata, collection_default_mood='neutral'):
        """
        Metadata ke basis pe mood assign karta hai
        Priority: tags > description > collection default
        """
        # All text ko lowercase me convert karo
        text_content = ' '.join([
            metadata.get('title', ''),
            metadata.get('description', ''),
            ' '.join(metadata.get('tags', []))
        ]).lower()
        
        mood_scores = {}
        
        # Har mood ke keywords check karo
        for mood, keywords in MoodMapper.MOOD_KEYWORDS.items():
            score = sum(1 for keyword in keywords if keyword in text_content)
            if score > 0:
                mood_scores[mood] = score
        
        # Highest score wala mood return karo
        if mood_scores:
            return max(mood_scores, key=mood_scores.get)
        
        # Agar koi match nahi, default return karo
        return collection_default_mood