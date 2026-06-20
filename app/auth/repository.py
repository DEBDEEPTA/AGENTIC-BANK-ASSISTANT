from sqlalchemy import text
from app.database.mysql import engine


class AuthRepository:

    def get_customer(self,account_no: str):
        sql = """
        SELECT *
        FROM active_customers
        WHERE account_no = :account_no
        """

        with engine.connect() as conn:

            result = conn.execute(
                text(sql),
                {
                    "account_no": account_no
                }
            )

            return result.fetchone()

    def get_admin(self,admin_id: int):

        sql = """
        SELECT *
        FROM active_admins
        WHERE admin_id = :admin_id
        """

        with engine.connect() as conn:

            result = conn.execute(
                text(sql),
                {
                    "admin_id": admin_id
                }
            )

            return result.fetchone()