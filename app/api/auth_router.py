from fastapi import APIRouter
from fastapi import HTTPException
from app.auth.schemas import CustomerLoginRequest
from app.auth.schemas import AdminLoginRequest
from app.auth.service import AuthService
from app.auth.schemas import TokenResponse

router = APIRouter( prefix="/auth",tags=["Authentication"])
service = AuthService()

@router.post("/customer/login",response_model=TokenResponse)
def customer_login(request: CustomerLoginRequest):
    token_response = service.customer_login( request)

    if not token_response:
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

    return token_response

@router.post("/admin/login",response_model=TokenResponse)
def admin_login(request: AdminLoginRequest):
    token_response = service.admin_login(request)

    if not token_response:
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

    return token_response