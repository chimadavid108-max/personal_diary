
class DiaryError(Exception):
    pass
    
class EntryNotFoundError(DiaryError):
    pass
    
class InvalidEntryError(DiaryError): # empty title/content
    pass 
    
class IncorrectPasswordError(DiaryError):
    pass
    
class DiaryLockedError(DiaryError):
    pass
    