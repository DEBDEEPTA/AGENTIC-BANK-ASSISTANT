from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.mysql import Base


class ActiveAdmin(Base):

    __tablename__ = "active_admins"

    admin_id = Column(
        Integer,
        primary_key=True
    )

    password = Column(
        String(255),
        nullable=False
    )