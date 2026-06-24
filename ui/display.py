
from datetime import datetime
from config import DIVIDER_WIDTH as dw

def line(char="=", width=dw):
    return char * width

def print_header(title):
    print("\n" + line())
    print(f"  🔐 {title.upper()}")
    print(line())
    
def print_entry(entry):
    date = datetime.fromisoformat(entry.created_at).strftime("%d %b %Y")
    
    print(line())
    print(f"  [{entry.entry_id}] {entry.title}")
    print(f"  📅 {date}  {entry.MOOD_EMOJI.get(entry.mood, '❔')} {entry.mood}")
    print(f"  🏷️ {', '.join(entry.tags) if entry.tags else 'No tag'}")
    print(line())
    print(f"  {entry.content}")
    print(line())
    
def print_entries_list(entries):
    print("\n" + line())
    print(f"  📖 ALL ENTRIES ({len(entries)})")
    print(line())
    
    if entries:
        for i, entry in enumerate(entries, 1):
            print(f"  {i}. [{entry.entry_id}] {entry} ")
    else:
        print("  🗒️ No entries yet.")
    print(line())
    
def print_menu():
    print("\n" + line())
    print("  📓 PERSONAL DIARY — MAIN MENU")
    print(line())
    print("  1. ✏️  Write new entry")
    print("  2. 📖  View all entries")
    print("  3. 🔍  Search entries")
    print("  4. 🗑️  Delete entry")
    print("  5. 📊  Stats")
    print("  6. 📋  Open entry")
    print("  0. 💾  Save & Exit")
    print(line())
    
def print_search_results(entries, query):
    print("\n" + line())
    print(f"  🔍 SEARCH RESULTS ({len(entries)}) |  {query}")
    print(line())
    
    if entries:
        for entry in entries:
            print(f"  {entry}")
    else:
        print("  No results found.")
    print(line())
    