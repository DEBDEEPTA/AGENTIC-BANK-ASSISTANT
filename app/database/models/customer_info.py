from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database.mysql import Base


class CustomerInfo(Base):

    __tablename__ = "customer_info"

    account_no = Column(
        String(20),
        ForeignKey(
            "active_customers.account_no"
        ),
        primary_key=True
    )

    customer_name = Column(String(100))
    email = Column(String(100))
    phone_no = Column(String(20))

    date_of_birth = Column(Date)

    gender = Column(String(20))
    address = Column(String(500))

    city = Column(String(100))
    state = Column(String(100))
    pincode = Column(String(10))

    pan_no = Column(String(20))
    aadhaar_no = Column(String(20))

    home_branch_code = Column(String(20))
    home_branch_address = Column(String(500))

    customer = relationship(
        "ActiveCustomer",
        back_populates="customer_info"
    )

    account_info = relationship(
        "AccountInfo",
        back_populates="customer",
        uselist=False,
        cascade="all, delete-orphan"
    )