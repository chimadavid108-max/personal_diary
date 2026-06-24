# 🔐 Personal Diary

A secure, encrypted command-line diary application built in Python. Write private entries, search by keyword, date, or mood, and protect everything with a password. Your data is encrypted on disk — nobody can read it without your password.

---

## ✨ Features

- 🔒 **Password protection** — diary is locked until the correct password is entered
- 🔐 **Fernet encryption** — all entries are encrypted on disk using your password as the key
- ✏️ **Write entries** — title, multi-line content, mood, and tags
- 📖 **View all entries** — sorted by most recent
- 🔍 **Search** — by keyword, date (YYYY-MM-DD), or mood
- 🗑️ **Delete entries** — by entry ID
- 📊 **Stats** — most frequent mood across all entries
- 💾 **Auto-save** — diary saves after every write and delete

---

## 🛠️ Tech Stack

- Python 3.10+
- `cryptography` — Fernet symmetric encryption
- `stdiomask` — password masking in terminal
- `hashlib` — SHA-256 password hashing
- `json` — data serialization before encryption

---

## 📁 Project Structure

```
personal_diary/
├── main.py              ← entry point
├── config.py            ← constants and file paths
├── exceptions.py        ← custom exceptions
├── data/
│   └── diary.enc        ← encrypted diary file (auto-created)
├── core/
│   ├── models.py        ← Entry class
│   ├── diary.py         ← Diary class (business logic)
│   ├── storage.py       ← encrypt/decrypt and save/load
│   └── security.py      ← hashing and Fernet encryption
└── ui/
    ├── display.py       ← all print/display functions
    └── cli.py           ← menu loop and user interaction
```

---

## 🚀 Getting Started

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/personal-diary.git
cd personal-diary
```

**2. Install dependencies**
```bash
pip install cryptography stdiomask
```

**3. Run the app**
```bash
python main.py
```

**4. First run** — enter any password. This becomes your permanent diary password. Keep it safe — there is no recovery option.

---

## 🖥️ Usage

```
================================================
  🔐  PERSONAL DIARY
================================================
  Welcome 👋. Enter your password:
  > ********

  ✅ Diary Unlocked. 3 entries found.

================================================
  📓 PERSONAL DIARY — MAIN MENU
================================================
  1. ✏️  Write new entry
  2. 📖  View all entries
  3. 🔍  Search entries
  4. 🗑️  Delete entry
  5. 📊  Stats
  6. 📋  Open entry
  0. 💾  Save & Exit
================================================
```

---

## 🔐 Security

- Passwords are hashed with SHA-256 before storage
- All diary data is encrypted using Fernet symmetric encryption
- The encryption key is derived from your password — the raw password is never stored
- After 3 failed password attempts the app exits automatically

---

## 📚 What I Learned

- Fernet encryption and deriving keys from passwords
- OOP with private attributes and access control (`__require_unlock`)
- Separation of concerns — pure core logic vs I/O shell
- Custom exception hierarchies
- Saving and loading encrypted JSON data

---

## 📄 License

MIT License — free to use and modify.

