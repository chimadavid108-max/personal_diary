from exceptions import (
    EntryNotFoundError,
    InvalidEntryError,
    DiaryLockedError,
    DiaryError,
)
from core.models import Entry
from core.security import hash_password, verify_password


class Diary:
    def __init__(self):
        self.__entries = {}
        self.__next_id = 1
        self.__password_hash = None
        self.__unlocked = False

    def __validate_id(self, entry_id):
        if entry_id not in self.__entries:
            raise EntryNotFoundError(f"No entry found with '{entry_id}'.")

    def __require_unlock(self):
        if not self.__unlocked:
            raise DiaryLockedError("Diary is locked. Unlock it first.")

    def add_entry(self, title, content, mood="neutral", tags=None):

        def _set_entry_id(entry):
            entry.entry_id = f"E{self.__next_id:03d}"

        self.__require_unlock()
        if not title.strip() or not content.strip():
            raise InvalidEntryError("Title or content cannot be empty.")

        entry = Entry(title, content, mood, tags)
        _set_entry_id(entry)

        self.__entries[entry.entry_id] = entry
        self.__next_id += 1
        return entry

    def get_entry(self, entry_id):
        self.__require_unlock()
        self.__validate_id(entry_id)
        return self.__entries[entry_id]

    def delete_entry(self, entry_id):
        self.__require_unlock()
        self.__validate_id(entry_id)
        return self.__entries.pop(entry_id)

    def all_entries(self):
        self.__require_unlock()
        entries = [e for e in self.__entries.values()]
        return sorted(entries, key=lambda e: e.created_at, reverse=True)

    def search_by_keyword(self, keyword):
        self.__require_unlock()
        return [e for e in self.__entries.values() if e.matches_keyword(keyword)]

    def search_by_date(self, date):
        self.__require_unlock()
        return [e for e in self.__entries.values() if e.matches_date(date)]

    def search_by_mood(self, mood):
        self.__require_unlock()
        return [e for e in self.__entries.values() if e.mood == mood]

    def search_by_tag(self,tag):
        self.__require_unlock()
        return [e for e in self.__entries.values() if tag in e.tags]

    def entry_count(self):
        return len(self.__entries)

    def set_password(self, password):
        if self.__password_hash is not None:
            raise DiaryError("Password already set. Cannot overwrite.")
        self.__password_hash = hash_password(password)

    def unlock(self, password):
        if verify_password(password, self.__password_hash):
            self.__unlocked = True
            return True
        return False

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
