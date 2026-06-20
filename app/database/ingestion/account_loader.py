from pathlib import Path

from app.database.mysql import SessionLocal
from app.database.models import AccountInfo

from app.database.ingestion.excel_loader import ExcelLoader


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "mysql_seed"


def load_account_info():

    file_path = DATA_DIR / "account_info.xlsx"
    records = ExcelLoader.load_excel(file_path)
    db = SessionLocal()

    try:

        for row in records:

            account = AccountInfo(

                account_no=row["account_no"],
                net_balance=float(row["net_balance"]),
                arrear_balance=float(row["arrear_balance"]),
                avg_monthly_balance=float(row["avg_monthly_balance"]),
                avg_quarterly_balance=float(row["avg_quarterly_balance"]),
                avg_yearly_balance=float(row["avg_yearly_balance"])
            )

            db.merge(account)

        db.commit()

        print(f"Loaded {len(records)} Account Records")

    finally:
        db.close()