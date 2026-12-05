
from sqlalchemy import (
    Integer,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Inventory(Base):

    __tablename__ = "inventory"

    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "warehouse_id",
            name="unique_product_warehouse"
        ),

        CheckConstraint(
            "quantity >= 0",
            name="positive_inventory"
        ),

        CheckConstraint(
            "safety_stock >= 0",
            name="positive_safety_stock"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id")
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    safety_stock: Mapped[int] = mapped_column(
        Integer,
        default=20
    )
