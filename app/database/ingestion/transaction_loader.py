from pathlib import Path

from app.database.mysql import SessionLocal
from app.database.models import TransactionInfo

from app.database.ingestion.excel_loader import ExcelLoader


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "mysql_seed"


def load_transaction_info():

    file_path = DATA_DIR / "transactions_info.xlsx"
    records = ExcelLoader.load_excel(file_path)
    db = SessionLocal()

    try:

        for row in records:

            transaction = TransactionInfo(

                transaction_id=int(row["transaction_id"]),
                account_no=row["account_no"],

                transaction_date=row["transaction_date"],
                transaction_type=row["transaction_type"],

                amount=float(row["amount"]),
                balance_after_transaction=float(row["balance_after_transaction"]),

                remarks=row["remarks"]
            )

            db.merge(transaction)

        db.commit()

        print(f"Loaded {len(records)} Transactions")

    finally:
        db.close()