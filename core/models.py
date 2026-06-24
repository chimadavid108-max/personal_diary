
from datetime import datetime

class Entry:
    MOOD_EMOJI = {"happy": "😊", "neutral": "😐", "sad": "😢", "excited": "🤩", "anxious": "😰"}
    
    def __init__(self, title, content, mood="neutral", tags=None):
        self.entry_id   = None
        self.title      = title
        self.content    = content
        self.mood       = mood
        self.created_at = datetime.now().isoformat()
        self.tags       = tags if tags is not None else []
        
    def to_dict(self):
        return {
            "entry_id"  : self.entry_id,
            "title"     : self.title,
            "content"   : self.content,
            "mood"      : self.mood,
            "created_at": self.created_at,
            "tags"      : self.tags
        }
    
    @classmethod
    def from_dict(cls, data):
        entry = cls(
            data["title"], data["content"], data["mood"], data["tags"]
        )
        entry.entry_id = data["entry_id"]
        entry.created_at = data["created_at"]
        return entry
        
    def matches_keyword(self, keyword):
        keyword = keyword.lower() 
        return keyword in self.title.lower() or keyword in self.content.lower()
    
    def matches_date(self, date_string):
        return self.created_at.startswith(date_string)
        
    def __str__(self):
        date = datetime.fromisoformat(self.created_at).strftime("%d %b %Y")
        title = self.title[:47] + "..." if len(self.title) > 50 else self.title
        return f"{date} {self.MOOD_EMOJI.get(self.mood, '❔')} {title}"   
            