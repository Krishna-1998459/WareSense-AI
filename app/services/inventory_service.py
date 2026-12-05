
from fastapi import HTTPException

from sqlalchemy import update
from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.models.stock_movement import StockMovement


def process_stock_movement(db: Session, movement):

    inventory = db.get(
        Inventory,
        movement.inventory_id
    )

    if inventory is None:

        raise HTTPException(
            status_code=404,
            detail="Inventory record not found"
        )

    statement = update(Inventory).where(
        Inventory.id == movement.inventory_id
    )

    if movement.movement_type == "IN":

        statement = statement.values(
            quantity=Inventory.quantity + movement.quantity
        )

    else:

        statement = statement.where(
            Inventory.quantity >= movement.quantity
        ).values(
            quantity=Inventory.quantity - movement.quantity
        )

    try:

        result = db.execute(statement)

        if result.rowcount != 1:

            raise HTTPException(
                status_code=400,
                detail="Insufficient stock or unavailable inventory"
            )

        stock_record = StockMovement(
            inventory_id=inventory.id,
            movement_type=movement.movement_type,
            quantity=movement.quantity,
            reason=movement.reason
        )

        db.add(stock_record)

        db.refresh(inventory)

        current_quantity = inventory.quantity

        low_stock = (
            current_quantity <= inventory.safety_stock
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    return {
        "message": "Stock movement completed",
        "inventory_id": inventory.id,
        "movement_type": movement.movement_type,
        "movement_quantity": movement.quantity,
        "current_quantity": current_quantity,
        "low_stock_alert": low_stock
    }
