
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class InventoryCreate(BaseModel):

    product_id: int = Field(gt=0)

    warehouse_id: int = Field(gt=0)

    quantity: int = Field(
        default=0,
        ge=0
    )

    safety_stock: int = Field(
        default=20,
        ge=0
    )


class InventoryResponse(InventoryCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )


class StockMovementCreate(BaseModel):

    inventory_id: int = Field(gt=0)

    movement_type: Literal["IN", "OUT"]

    quantity: int = Field(gt=0)

    reason: str = Field(
        min_length=3,
        max_length=250
    )
