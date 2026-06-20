from app.database.ingestion.active_customer_loader import load_active_customers
from app.database.ingestion.customer_loader import load_customer_info
from app.database.ingestion.account_loader import load_account_info
from app.database.ingestion.transaction_loader import load_transaction_info


def run():

    print("\n========== MYSQL INGESTION ==========\n")

    load_active_customers()
    load_customer_info()
    load_account_info()
    load_transaction_info()

    print("\n========== COMPLETED ==========\n")


if __name__ == "__main__":
    run()