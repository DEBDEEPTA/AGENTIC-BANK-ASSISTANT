from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database.mysql import Base


class TransactionInfo(Base):

    __tablename__ = "transaction_info"

    transaction_id = Column(
        Integer,
        primary_key=True
    )

    account_no = Column(
        String(20),
        ForeignKey(
            "active_customers.account_no"
        ),
        nullable=False
    )

    transaction_date = Column(
        DateTime,
        nullable=False
    )

    transaction_type = Column(
        String(20),
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    balance_after_transaction = Column(
        Float,
        nullable=False
    )

    remarks = Column(
        String(255)
    )

    customer = relationship(
        "ActiveCustomer",
        back_populates="transactions"
    )