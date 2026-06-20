from datetime import datetime
from datetime import timedelta
from jose import JWTError
from jose import jwt

from app.core.config import settings

ALGORITHM = settings.ALGORITHM

ACCESS_TOKEN_EXPIRE_MINUTES = settings.TOKEN_TIMEOUT


def create_access_token(payload: dict):

    payload = payload.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    payload.update(
        {
            "exp": expire
        }
    )

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def decode_token(token: str):

    return jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[ALGORITHM]
    )

def validate_token(token: str):
    try:
        payload = decode_token(token)
        return payload
    except JWTError:
        return None

if __name__=="__main__":
    # DEBUG
    print(settings.TOKEN_TIMEOUT)
    print(type(settings.TOKEN_TIMEOUT))