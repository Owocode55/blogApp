from passlib.context import CryptContext


pwd_ctx = CryptContext(schemes=["bcrypt"])
class hashing():
    def bcrypt_hash(password:str):
        return pwd_ctx.hash(password)
 
    def bcrypt_verify(plain_pwd : str , hashed_pwd : str):
        return pwd_ctx.verify(plain_pwd , hashed_pwd)