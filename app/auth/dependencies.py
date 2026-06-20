from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from app.auth.jwt_handler import decode_token

security = HTTPBearer(auto_error=False)

def get_current_user( credentials: HTTPAuthorizationCredentials | None =Depends(security)):

    if credentials is None:
        return None
    payload = decode_token(credentials.credentials)

    if not payload:

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

    return payload