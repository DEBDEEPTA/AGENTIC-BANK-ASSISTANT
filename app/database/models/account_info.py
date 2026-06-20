from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database.mysql import Base


class AccountInfo(Base):

    __tablename__ = "account_info"

    account_no = Column(
        String(20),
        ForeignKey(
            "customer_info.account_no"
        ),
        primary_key=True
    )

    net_balance = Column(
        Float,
        default=0.0
    )

    arrear_balance = Column(
        Float,
        default=0.0
    )

    avg_monthly_balance = Column(
        Float,
        default=0.0
    )

    avg_quarterly_balance = Column(
        Float,
        default=0.0
    )

    avg_yearly_balance = Column(
        Float,
        default=0.0
    )

    customer = relationship(
        "CustomerInfo",
        back_populates="account_info"
    )