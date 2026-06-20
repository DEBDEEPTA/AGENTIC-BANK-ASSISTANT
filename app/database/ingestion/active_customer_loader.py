from pathlib import Path

from app.database.mysql import SessionLocal
from app.database.models import ActiveCustomer
from app.database.ingestion.excel_loader import ExcelLoader


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "mysql_seed"


def load_active_customers():

    file_path = DATA_DIR / "active_customers.xlsx"
    records = ExcelLoader.load_excel(file_path)
    db = SessionLocal()

    try:

        for row in records:

            customer = ActiveCustomer(
                account_no=row["account_no"],
                customer_id=int(row["customer_id"]),
                password=row["password"],
                phone_no=str(row["phone_no"])
            )

            db.merge(customer)

        db.commit()

        print(f"Loaded {len(records)} Active Customers")

    finally:
        db.close()