from pathlib import Path

from app.database.mysql import SessionLocal
from app.database.models import CustomerInfo
from app.database.ingestion.excel_loader import ExcelLoader


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "mysql_seed"


def load_customer_info():

    file_path = DATA_DIR / "customer_info.xlsx"
    records = ExcelLoader.load_excel(file_path)
    db = SessionLocal()

    try:

        for row in records:

            customer = CustomerInfo(

                account_no=row["account_no"],
                customer_name=row["customer_name"],
                email=row["email"],
                phone_no=str(row["phone_no"]),

                date_of_birth=row["date_of_birth"],
                gender=row["gender"],

                address=row["address"],
                city=row["city"],
                state=row["state"],

                pincode=int(row["pincode"]),

                pan_no=row["pan_no"],
                aadhaar_no=str(row["aadhaar_no"]),

                home_branch_code=row["home_branch_code"],
                home_branch_address=row["home_branch_address"]
            )

            db.merge(customer)

        db.commit()

        print(f"Loaded {len(records)} Customer Records")

    finally:
        db.close()