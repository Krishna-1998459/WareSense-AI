
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Warehouse(Base):

    __tablename__ = "warehouses"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True
    )

    location: Mapped[str] = mapped_column(
        String(150)
    )

    capacity: Mapped[int] = mapped_column(
        Integer
    )
