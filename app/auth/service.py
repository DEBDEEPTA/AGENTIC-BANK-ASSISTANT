from app.auth.schemas import CustomerLoginRequest
from app.auth.schemas import AdminLoginRequest
from app.auth.schemas import TokenResponse

from app.auth.repository import AuthRepository
from app.auth.jwt_handler import create_access_token

class AuthService:

    def __init__(self):
        self.repo = AuthRepository()

    def customer_login(self,request: CustomerLoginRequest) -> TokenResponse | None:

        customer = self.repo.get_customer(request.account_no)
        if not customer:
            return None
        if customer.password != request.password:
            return None

        payload = {
            "role": "customer",
            "customer_id": customer.customer_id,
            "account_no": customer.account_no
        }

        token = create_access_token(payload)
        return TokenResponse(access_token=token)

    def admin_login(self,request: AdminLoginRequest) -> TokenResponse | None:
        admin = self.repo.get_admin(request.admin_id)

        if not admin:
            return None
        if admin.password != request.password:
            return None

        payload = {
            "role": "admin",
            "admin_id": admin.admin_id
        }

        token = create_access_token(payload)

        return TokenResponse(access_token=token)