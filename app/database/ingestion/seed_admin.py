from app.database.mysql import SessionLocal
from app.database.models import (ActiveCustomer,ActiveAdmin,CustomerInfo,AccountInfo,TransactionInfo)

db = SessionLocal()

admin = ActiveAdmin(admin_id=100,password="admin123")

try:
    db.add(admin)
    db.commit()

    print("Admin data inserted")
finally:
    db.close()

