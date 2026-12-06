from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.inventory import Inventory

from app.intelligence.forecasting import forecast_demand
from app.intelligence.risk_engine import calculate_stockout_risk
from app.intelligence.transfer_engine import recommend_transfer


router = APIRouter(
    prefix="/api/v1/intelligence",
    tags=["AI Intelligence"]
)


# Demand forecasting

@router.get("/forecast/{product_id}/{warehouse_id}")
def get_forecast(product_id: int, warehouse_id: int):

    try:
        return forecast_demand(product_id, warehouse_id)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Stockout risk prediction

@router.get("/stockout-risk/{inventory_id}")
def get_stockout_risk(
    inventory_id: int,
    daily_demand: float | None = Query(default=None, ge=0),
    db: Session = Depends(get_db)
):

    inventory = db.get(Inventory, inventory_id)

    if inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    product = db.get(Product, inventory.product_id)
    warehouse = db.get(Warehouse, inventory.warehouse_id)

    if product is None or warehouse is None:
        raise HTTPException(
            status_code=409,
            detail="Invalid inventory relationships"
        )

    demand_source = "User supplied estimate"

    if daily_demand is None:
        try:
            forecast = forecast_demand(
                inventory.product_id,
                inventory.warehouse_id
            )

            daily_demand = forecast["average_daily_demand"]
            demand_source = "Synthetic ML forecast"

        except ValueError as error:
            raise HTTPException(
                status_code=400,
                detail=str(error)
            )

    risk = calculate_stockout_risk(
        inventory.quantity,
        daily_demand,
        product.supplier_lead_time,
        inventory.safety_stock
    )

    return {
        "product": product.name,
        "warehouse": warehouse.name,
        "demand_source": demand_source,
        **risk
    }


# Smart warehouse transfer

@router.get("/transfer")
def get_transfer(
    source_inventory_id: int,
    destination_inventory_id: int,
    db: Session = Depends(get_db)
):

    source = db.get(Inventory, source_inventory_id)
    destination = db.get(Inventory, destination_inventory_id)

    if source is None or destination is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    if source.id == destination.id:
        raise HTTPException(
            status_code=400,
            detail="Source and destination must be different"
        )

    if source.product_id != destination.product_id:
        raise HTTPException(
            status_code=400,
            detail="Products must be the same"
        )

    product = db.get(Product, source.product_id)

    source_warehouse = db.get(
        Warehouse, source.warehouse_id
    )

    destination_warehouse = db.get(
        Warehouse, destination.warehouse_id
    )

    if (
        product is None
        or source_warehouse is None
        or destination_warehouse is None
    ):
        raise HTTPException(
            status_code=409,
            detail="Invalid inventory relationships"
        )

    try:
        source_forecast = forecast_demand(
            source.product_id,
            source.warehouse_id
        )

        destination_forecast = forecast_demand(
            destination.product_id,
            destination.warehouse_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    recommendation = recommend_transfer(
        destination.quantity,
        destination_forecast["average_daily_demand"],
        destination.safety_stock,
        source.quantity,
        source_forecast["average_daily_demand"],
        source.safety_stock,
        product.supplier_lead_time
    )

    return {
        "product": product.name,
        "source": source_warehouse.name,
        "destination": destination_warehouse.name,
        "demand_source": "Synthetic ML forecast",
        **recommendation
    }