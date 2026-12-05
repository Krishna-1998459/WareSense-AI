
from decimal import Decimal

from sqlalchemy import String, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Product(Base):

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    sku: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        index=True,
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(150)
    )

    category: Mapped[str] = mapped_column(
        String(100)
    )

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2)
    )

    supplier_lead_time: Mapped[int] = mapped_column(
        Integer,
        default=7
    )
