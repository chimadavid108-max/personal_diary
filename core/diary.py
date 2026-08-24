import copy
import functools

from exceptions import (
    EntryNotFoundError,
    InvalidEntryError,
    DiaryLockedError,
    DiaryError
)
from core.models import Entry
from core.security import hash_password, verify_password


# ───── Decorators ────────────────────────────────
def validate_id(func):
    @functools.wraps(func)
    def wrapper(self, entry_id, *args, **kwargs):
        entry_id = entry_id.strip().upper()
        if entry_id not in self._Diary__entries:
            raise EntryNotFoundError(f"No entry found with '{entry_id}'.")
        return func(self, entry_id, *args, **kwargs)
    return wrapper


def login_required(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not DiarySession.is_unlocked():
            raise DiaryLockedError(
                f"Diary is locked. Unlock before calling {func.__name__}()"
            )
        return func(self, *args, **kwargs)
    return wrapper
# ─────────────────────────────────────——————————————


class DiarySession:
    """Checks password before unlock and unlock"""
    _unlocked = False
    
    @classmethod
    def unlock(cls, password, hashed_password):
        if verify_password(password, hashed_password):
            cls._unlocked = True
    
    @staticmethod
    def is_unlocked():
        return DiarySession._unlocked


class Diary:
    def __init__(self):
        self.__entries = {}
        self.__next_id = 1
        self.__password_hash = None
        self.__history = []

    def set_password(self, password):
        if self.__password_hash is not None:
            raise DiaryError("Password already set. Cannot overwrite.")
        self.__password_hash = hash_password(password)

    def unlock(self, password):
        DiarySession.unlock(password, self.__password_hash)

    def entry_count(self):
        return len(self.__entries)
    
    @login_required
    def add_entry(self, title, content, mood="neutral", tags=None):
        def _set_entry_id(entry):
            entry.entry_id = f"E{self.__next_id:03d}"
        entry = Entry(title, content, mood, tags)
        _set_entry_id(entry)
        
        self.__history.append(copy.deepcopy(self.__entries))
        self.__entries[entry.entry_id] = entry
        self.__next_id += 1
        return entry

    def undo_entry(self):
        if not self.__history:
            raise DiaryError("Nothing to undo.")
        self.__entries = self.__history.pop()
    
    @validate_id
    @login_required
    def get_entry(self, entry_id):
        return self.__entries[entry_id]
    
    @validate_id
    @login_required
    def delete_entry(self, entry_id):
        return self.__entries.pop(entry_id)

    @login_required
    def all_entries(self):
        entries = (e for e in self.__entries.values())
        return sorted(entries, key=lambda e: e.created_at, reverse=True)
    
    @login_required
    def search(self, predicate):
        return [e for e in self.__entries.values() if predicate(e)]
    
    # ───── SETUP HELPERS ───────────────────────────────
    def get_password(self):
        return self.__password_hash

    def get_next_id(self):
        return self.__next_id

    def _set_password_hash(self, p_hash):
        self.__password_hash = p_hash

    def _set_next_id(self, n_id):
        self.__next_id = n_id

    def _set_entries(self, entry):
        self.__entries[entry.entry_id] = entry

    @classmethod
    def from_saved_data(cls, password_hash, entries, next_id):
        diary = cls()
        diary._set_password_hash(password_hash)
        diary._set_next_id(next_id)
        for entry in entries:
            diary._set_entries(entry)
        return diary
