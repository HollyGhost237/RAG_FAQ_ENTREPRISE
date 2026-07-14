import bcrypt

MAX_BYTES = 72

def hash_password(password: str) -> str:
    pwd_bytes = password.encode("utf-8")[:MAX_BYTES]
    hashed = bcrypt.hashpw(pwd_bytes, bcrypt.gensalt(rounds=12))
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    pwd_bytes = plain_password.encode("utf-8")[:MAX_BYTES]

    try:
        return bcrypt.checkpw(pwd_bytes, hashed_password.encode("utf-8"))
    except ValueError:
        return False