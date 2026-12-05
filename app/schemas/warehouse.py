
from pydantic import BaseModel, Field, ConfigDict


class WarehouseCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    location: str = Field(
        min_length=2,
        max_length=150
    )

    capacity: int = Field(
        gt=0
    )


class WarehouseResponse(WarehouseCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )
