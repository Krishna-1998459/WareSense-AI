
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):

    sku: str = Field(
        min_length=3,
        max_length=50
    )

    name: str = Field(
        min_length=2,
        max_length=150
    )

    category: str = Field(
        min_length=2,
        max_length=100
    )

    unit_price: Decimal = Field(
        gt=0,
        max_digits=10,
        decimal_places=2
    )

    supplier_lead_time: int = Field(
        default=7,
        ge=1,
        le=365
    )


class ProductResponse(ProductCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )
