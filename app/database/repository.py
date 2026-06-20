from sqlalchemy.orm import Session

from app.database.models import ActiveCustomer
from app.database.models import ActiveAdmin


class AuthRepository:

    def get_customer_by_account(self,db: Session,account_no: int):

        return (
            db.query(ActiveCustomer)
            .filter(
                ActiveCustomer.account_no == account_no
            )
            .first()
        )

    def get_admin_by_id(self,db: Session,admin_id: int):

        return (
            db.query(ActiveAdmin)
            .filter(
                ActiveAdmin.admin_id == admin_id
            )
            .first()
        )