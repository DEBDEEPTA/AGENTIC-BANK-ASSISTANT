from pydantic import BaseModel

class CustomerLoginRequest(BaseModel):
    account_no: str
    password: str


class AdminLoginRequest(BaseModel):
    admin_id: int
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"