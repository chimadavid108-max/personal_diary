
import os

APP_NAME = "Personal Diary"
DIVIDER_WIDTH = 48
VALID_MOODS = ["happy", "neutral", "sad", "excited", "anxious"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DIARY_FILE = os.path.join(DATA_DIR, "diary.enc")
os.makedirs(DATA_DIR, exist_ok=True)
