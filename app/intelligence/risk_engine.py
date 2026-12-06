
from math import ceil, isfinite


def calculate_stockout_risk(
    quantity,
    daily_demand,
    lead_time,
    safety_stock
):

    if (
        not isfinite(daily_demand)
        or daily_demand < 0
        or quantity < 0
        or safety_stock < 0
        or lead_time <= 0
    ):
        raise ValueError("Invalid inventory parameters")

    if daily_demand == 0:
        return {
            "risk_level": "UNKNOWN",
            "days_until_stockout": None,
            "recommended_restock": None
        }

    days_remaining = quantity / daily_demand

    required_stock = ceil(
        daily_demand * lead_time + safety_stock
    )

    restock = max(0, required_stock - quantity)

    if days_remaining <= lead_time:
        risk = "CRITICAL"

    elif quantity < required_stock:
        risk = "HIGH"

    else:
        risk = "LOW"

    return {
        "available_stock": quantity,
        "average_daily_demand": round(daily_demand, 2),
        "days_until_stockout": round(days_remaining, 2),
        "supplier_lead_time": lead_time,
        "required_stock": required_stock,
        "recommended_restock": restock,
        "risk_level": risk
    }
