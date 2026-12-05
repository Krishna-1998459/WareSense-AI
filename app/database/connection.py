
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings


database_options = {}

if settings.DATABASE_URL.startswith("sqlite"):

    database_options["connect_args"] = {
        "check_same_thread": False
    }


engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    **database_options
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


def get_db():

    database = SessionLocal()

    try:

        yield database

    finally:

        database.close()
