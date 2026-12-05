
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.core.config import settings
from app.database.connection import engine

# Import warehouse management API routers
from app.routes import products, warehouses, inventory


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "An AI-powered warehouse decision engine "
        "for predictive inventory management, "
        "intelligent stock redistribution and "
        "operational optimisation."
    )
)


# Register Product API
app.include_router(products.router)

# Register Warehouse API
app.include_router(warehouses.router)

# Register Inventory API
app.include_router(inventory.router)


@app.get("/", tags=["System"])
def home():

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "operational",
        "environment": settings.APP_ENV
    }


@app.get("/health", tags=["System"])
def health_check():

    try:

        with engine.connect() as connection:

            connection.execute(text("SELECT 1"))

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )

    return {
        "status": "healthy",
        "database": "connected",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


@app.get("/api/v1/capabilities", tags=["System"])
def capabilities():

    return {
        "application": settings.APP_NAME,
        "planned_modules": [
            "Multi-Warehouse Inventory Management",
            "Machine Learning Demand Forecasting",
            "Predictive Stockout Detection",
            "Smart Warehouse Redistribution",
            "Supplier Reliability Intelligence",
            "Inventory Anomaly Detection",
            "What-If Disruption Simulation",
            "AI Warehouse Copilot",
            "Explainable Decision Intelligence"
        ]
    }
