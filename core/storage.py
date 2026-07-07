import json
from config import BACKUP_FILE
from core.security import encrypt_data, decrypt_data
from core.models import Entry


def save_diary(filepath, diary, password, filepath_bk=BACKUP_FILE):
    data = {
        "password_hash": diary.get_password(),
        "entries": [e.to_dict() for e in diary.all_entries()],
        "next_id": diary.get_next_id(),
    }

    data_string = json.dumps(data)
    encrypted_bytes = encrypt_data(data_string, password)

    with open(filepath, "wb") as f:
        f.write(encrypted_bytes)
    with open(filepath_bk, "wb") as f:
        f.write(encrypted_bytes)


def load_diary(filepath, password):
    try:
        with open(filepath, "rb") as f:
            encrypted_bytes = f.read()

        json_string = decrypt_data(encrypted_bytes, password)
        data = json.loads(json_string)

        return {
            "password_hash": data["password_hash"],
            "entries": [Entry.from_dict(e) for e in data["entries"]],
            "next_id": data["next_id"],
        }
    except FileNotFoundError:
        return None
