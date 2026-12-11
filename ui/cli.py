import sys
import time
import stdiomask
from collections import Counter
from config import DIARY_FILE, VALID_MOODS, MAX_LOGIN_ATTEMPTS
from exceptions import (
    DiaryError,
    EntryNotFoundError,
    InvalidEntryError,
    DiaryLockedError,
    IncorrectPasswordError,
)
from core.diary import Diary
from core.storage import load_diary, save_diary
from ui.display import (
    line,
    print_header,
    print_menu,
    print_entry,
    print_entries_list,
    print_search_results,
)


def clear_screen():
    print("\033[H\033[2J", end="")


def progress_bar(seconds):
    for i in range(1, 21):
        time.sleep(seconds / 20)
        sys.stdout.write(f"\r[{'.' * i}{' ' * (20 - i)}] {i * 5}%")
        sys.stdout.flush()


def search_menu(diary):
    while True:
        print("\n" + line("-"))
        print("  Search Menu")
        print(line("-"))
        print("  1. By keyword")
        print("  2. By date (YYYY-MM-DD)")
        print("  3. By mood")
        print("  4. By tag")
        print("  0. Back")
        print(line("-"))

        choice = input("  Choose: ").strip()

        if choice == "1":
            keyword = input("\n  Keyword: ").lower().strip()
            return (
                diary.search(lambda e: e.matches_keyword(keyword)),
                f"By keyword '{keyword}'",
            )

        elif choice == "2":
            date = input("  Date (YYYY-MM-DD): ").strip()
            return diary.search(lambda e: e.matches_date(date)), f"By date '{date}'"

        elif choice == "3":
            mood = input("  Mood: ").lower().strip()
            return diary.search(lambda e: e.mood == mood), f"By mood '{mood}'"

        elif choice == "4":
            tag = input("\n  Tag: ").lower().strip()
            return diary.search(lambda e: tag in e.tags), f"By tag '{tag}'"

        elif choice == "0":
            return "B", "back"

        else:
            print("\n  ❌ Invalid choice.")
            time.sleep(1)
            clear_screen()


def collect_input():
    title = input("\n  Title: ").strip().title()

    print("  Content (type END on new line when done):")
    content_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        content_lines.append(line)
    content = "\n".join(content_lines).strip()

    mood = input("  Mood (happy/neutral/sad/excited/anxious): ").strip().lower()
    if mood not in VALID_MOODS:
        mood = "neutral"

    tags_input = input("  Tags (comma-separated, or Enter to skip): ")
    tags = (
        [t.strip().lower() for t in tags_input.split(",") if t.strip()]
        if tags_input.strip()
        else []
    )
    return (title, content, mood, tags)


def run(title):
    print_header(title)

    print("  Welcome 👋. Enter your password:")
    for attempt in range(MAX_LOGIN_ATTEMPTS):
        password = stdiomask.getpass(prompt="  > ", mask="*")
        try:
            data = load_diary(DIARY_FILE, password)
            break
        except IncorrectPasswordError:
            print(f"  ❌ Wrong password. {2 - attempt} attempt(s) left.\n")
    else:
        print("  🔒 Too many failed attempts. Goodbye.")
        return

    if data is None:
        diary = Diary()
        diary.set_password(password)
    else:
        diary = Diary.from_saved_data(
            data["password_hash"], data["entries"], data["next_id"]
        )

    diary.unlock(password)
    print(f"\n  ✅ Diary Unlocked. {diary.entry_count()} entries found.\n")
    progress_bar(1)
    clear_screen()

    while True:
        try:
            print_menu()
            choice = input("  Choose: ").strip()

            if choice == "1":
                title, content, mood, tags = collect_input()
                entry = diary.add_entry(title, content, mood, tags)
                save_diary(DIARY_FILE, diary, password)
                print(f"\n  ✅ Entry saved — {entry.entry_id}")

            elif choice == "2":
                print_entries_list(diary.all_entries())

            elif choice == "3":
                clear_screen()
                result, query = search_menu(diary)
                if result != "B":
                    print_search_results(result, query)

            elif choice == "4":
                e_id = input("\n  Entry ID: ").strip().upper()
                entry = diary.delete_entry(e_id)
                save_diary(DIARY_FILE, diary, password)
                print(f"  🗑️ Entry deleted — {entry.entry_id}")

            elif choice == "5":
                moods = [e.mood for e in diary.all_entries()]
                print(line())
                print("  📊 STATS")
                print(line())
                if len(moods) > 0:
                    mood, count = Counter(moods).most_common(1)[0]
                    print(f"  {mood.capitalize()} — {count}")
                else:
                    print("  📃 No data yet.")
                print(line())

            elif choice == "6":
                e_id = input("\n  Entry ID: ").strip().upper()
                entry = diary.get_entry(e_id)
                clear_screen()
                print_entry(entry)

            elif choice == "7":
                diary.undo_entry()
                save_diary(DIARY_FILE, diary, password)
                print("  ✅ Undone Entry.")

            elif choice == "0":
                a = input("\n  Exit? (yes/no): ").strip().lower()
                if a in ["y", "yes"]:
                    save_diary(DIARY_FILE, diary, password)
                    print("  👋 Goodbye\n")
                    break

            else:
                print("\n  ❌ Invalid Option.")
                progress_bar(1)
                clear_screen()
                continue

        except DiaryError as e:
            print(f"  ❌ {e}")

        except EntryNotFoundError as e:
            print(f"  ❌ {e}")

        except InvalidEntryError as e:
            print(f"  ❌ {e}")

        except DiaryLockedError as e:
            print(f"  ❌ {e}")

        input("\n  Press Enter to continue... ")
        clear_screen()
