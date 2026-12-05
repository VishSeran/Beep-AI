
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


def hash_password(text:str) -> str:
    
    return password_hash.hash(text)

def verify_hash_password(text:str, hash_text:str) -> bool:
    
    return password_hash.verify(text, hash_text)