import os
from dotenv import load_dotenv

load_dotenv()

MAX_LOGIN_ATTEMPTS = int(os.getenv("MAX_LOGIN_ATTEMPTS", "3"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "WARNING")
DIARY_FILE_NAME = os.getenv("DIARY_FILE_NAME", "diary.enc")

APP_NAME = "Personal Diary"
DIVIDER_WIDTH = 48
VALID_MOODS = ["happy", "neutral", "sad", "excited", "anxious"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DIARY_FILE = os.path.join(DATA_DIR, DIARY_FILE_NAME)
BACKUP_FILE = os.path.join(DATA_DIR, "diary_backup.enc")

os.makedirs(DATA_DIR, exist_ok=True)
