from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime,timedelta
import os

pwt_context = CryptContext(schemes=["bcrypt"],deprecated="auto")

# Hash Password 
def hash_password(password:str):
    if len(password.encode("utf-8")) > 72:
        raise ValueError("Password too long")
    return pwt_context.hash(password)

# === verify password
def verify_password(plain:str,hashed:str):
    return pwt_context.verify(plain,hashed)

# == Create Token ===
def createToken(data:dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=1)
    token = jwt.encode(payload,os.getenv("SECRET_KEY"), algorithm=os.getenv("ALGORITHM"))
    return token

def verify_token(token):
    try:
        payload = jwt.decode(
            token,
            os.getenv("SECRET_KEY"),
            algorithms=os.getenv("ALGORITHM")
        )
        return payload
    except JWTError:
        return None

