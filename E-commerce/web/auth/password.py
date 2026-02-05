from passlib.context import CryptContext

pwd_context=CryptContext(
    schemes=["bcrypt"],
    deprecated='auto'

)

def hash_password(password: str) -> str:
    # bcrypt HARD limit: 72 bytes
    return pwd_context.hash(password.encode("utf-8")[:72])

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(
        plain_password.encode("utf-8")[:72],
        hashed_password
    )