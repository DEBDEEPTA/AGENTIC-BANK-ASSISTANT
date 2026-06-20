from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.mysql import Base


class ActiveCustomer(Base):

    __tablename__ = "active_customers"

    account_no = Column(
        String(20),
        primary_key=True
    )

    customer_id = Column(
        Integer,
        unique=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )

    phone_no = Column(
        String(20),
        nullable=False
    )

    customer_info = relationship(
        "CustomerInfo",
        back_populates="customer",
        uselist=False,
        cascade="all, delete-orphan"
    )

    transactions = relationship(
        "TransactionInfo",
        back_populates="customer",
        cascade="all, delete-orphan"
    )