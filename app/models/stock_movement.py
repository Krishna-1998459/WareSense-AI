
from datetime import datetime, timezone

from sqlalchemy import (
    String,
    Integer,
    ForeignKey,
    DateTime,
    CheckConstraint
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class StockMovement(Base):

    __tablename__ = "stock_movements"

    __table_args__ = (
        CheckConstraint(
            "quantity > 0",
            name="valid_movement_quantity"
        ),
        CheckConstraint(
            "movement_type IN ('IN', 'OUT')",
            name="valid_movement_type"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    inventory_id: Mapped[int] = mapped_column(
        ForeignKey("inventory.id")
    )

    movement_type: Mapped[str] = mapped_column(
        String(30)
    )

    quantity: Mapped[int] = mapped_column(
        Integer
    )

    reason: Mapped[str] = mapped_column(
        String(250)
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
