from passlib.context import CryptContext

password_context = CryptContext(schemes=['argon2'],deprecated='auto')

class Hash():
    def bcrypt(password: str) -> str:
        return password_context.hash(password)
    
    def verify(hashed_password, plain_password) -> bool:
        return password_context.verify(plain_password,hashed_password)