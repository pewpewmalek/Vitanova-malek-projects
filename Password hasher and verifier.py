from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(plain: str) -> str:
    return pwd_context.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

if __name__ == "__main__":
    hashed = hash_password("MyPass123")
    print(verify_password("MyPass123", hashed))
    print(verify_password("wrongpass", hashed))

