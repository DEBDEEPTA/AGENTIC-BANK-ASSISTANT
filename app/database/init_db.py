from app.database.mysql import Base
from app.database.mysql import engine
from app.database.models import *


def create_tables():
    Base.metadata.create_all(bind=engine)

    print("Tables created successfully.")


if __name__ == "__main__":

    create_tables()