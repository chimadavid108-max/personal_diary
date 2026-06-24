
import base64
import hashlib
from cryptography.fernet import Fernet, InvalidToken
from exceptions import IncorrectPasswordError

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
    
def verify_password(password, hashed):
    return hash_password(password) == hashed
    
def generate_key_from_password(password):
    digest = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(digest)
    
def encrypt_data(data_string, password):
    key = generate_key_from_password(password)
    f = Fernet(key)
    return f.encrypt(data_string.encode())
    
def decrypt_data(encrypted_bytes, password):
    try:
        key = generate_key_from_password(password)
        f = Fernet(key)
        decrypted_bytes = f.decrypt(encrypted_bytes)
        return decrypted_bytes.decode()
    except InvalidToken as e:
        return e
        raise IncorrectPasswordError(f"Incorrect password.")
        