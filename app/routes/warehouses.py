
from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db

from app.models.warehouse import Warehouse

from app.schemas.warehouse import (
    WarehouseCreate,
    WarehouseResponse
)


router = APIRouter(
    prefix="/api/v1/warehouses",
    tags=["Warehouses"]
)


@router.post(
    "/",
    response_model=WarehouseResponse,
    status_code=201
)
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db)
):

    new_warehouse = Warehouse(
        **warehouse.model_dump()
    )

    db.add(new_warehouse)

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Warehouse already exists"
        )

    db.refresh(new_warehouse)

    return new_warehouse


@router.get(
    "/",
    response_model=list[WarehouseResponse]
)
def get_warehouses(
    db: Session = Depends(get_db)
):

    return db.scalars(
        select(Warehouse)
    ).all()


@router.get(
    "/{warehouse_id}",
    response_model=WarehouseResponse
)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):

    warehouse = db.get(
        Warehouse,
        warehouse_id
    )

    if warehouse is None:

        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse
