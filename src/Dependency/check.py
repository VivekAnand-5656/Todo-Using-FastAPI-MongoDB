from fastapi.security import HTTPBearer
from fastapi import Depends, HTTPException
from src.auth.auth import verify_token

security = HTTPBearer()

def get_current_user(token=Depends(security)):

    data = verify_token(token.credentials)

    if not data:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

    return data