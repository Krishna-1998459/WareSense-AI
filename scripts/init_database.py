
from sqlalchemy import inspect

from app.database.connection import Base, engine

import app.models


def initialise_database():

    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)

    tables = inspector.get_table_names()

    print("=" * 45)
    print("WareSense AI Database Initialisation")
    print("=" * 45)

    for table in tables:
        print(f"[SUCCESS] Table available: {table}")

    print("=" * 45)
    print("Database initialised successfully!")


if __name__ == "__main__":
    initialise_database()
