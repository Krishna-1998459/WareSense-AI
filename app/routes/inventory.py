
from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db

from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.inventory import Inventory

from app.schemas.inventory import (
    InventoryCreate,
    InventoryResponse,
    StockMovementCreate
)

from app.services.inventory_service import (
    process_stock_movement
)


router = APIRouter(
    prefix="/api/v1/inventory",
    tags=["Inventory"]
)


@router.post(
    "/",
    response_model=InventoryResponse,
    status_code=201
)
def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):

    if db.get(Product, inventory.product_id) is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if db.get(Warehouse, inventory.warehouse_id) is None:

        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    new_inventory = Inventory(
        **inventory.model_dump()
    )

    db.add(new_inventory)

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Inventory record already exists or violates a constraint"
        )

    db.refresh(new_inventory)

    return new_inventory


@router.get(
    "/",
    response_model=list[InventoryResponse]
)
def get_inventory(
    db: Session = Depends(get_db)
):

    return db.scalars(
        select(Inventory)
    ).all()


@router.post("/movement")
def stock_movement(
    movement: StockMovementCreate,
    db: Session = Depends(get_db)
):

    return process_stock_movement(
        db,
        movement
    )


@router.get(
    "/low-stock",
    response_model=list[InventoryResponse]
)
def low_stock(
    db: Session = Depends(get_db)
):

    return db.scalars(
        select(Inventory).where(
            Inventory.quantity <= Inventory.safety_stock
        )
    ).all()

@router.get("/summary")
def inventory_summary(
    db: Session = Depends(get_db)
):

    inventory_records = db.scalars(
        select(Inventory)
    ).all()

    total_units = sum(
        record.quantity
        for record in inventory_records
    )

    low_stock_records = [
        record
        for record in inventory_records
        if record.quantity <= record.safety_stock
    ]

    out_of_stock_records = [
        record
        for record in inventory_records
        if record.quantity == 0
    ]

    total_records = len(inventory_records)

    healthy_records = (
        total_records - len(low_stock_records)
    )

    health_percentage = (
        round(
            healthy_records / total_records * 100,
            2
        )
        if total_records > 0
        else None
    )

    return {
        "total_inventory_records": total_records,
        "total_stock_units": total_units,
        "healthy_inventory_records": healthy_records,
        "low_stock_records": len(low_stock_records),
        "out_of_stock_records": len(out_of_stock_records),
        "inventory_health_percentage": health_percentage
    }
