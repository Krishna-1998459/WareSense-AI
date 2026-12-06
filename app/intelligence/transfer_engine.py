
from math import ceil


def recommend_transfer(
    destination_stock,
    destination_demand,
    destination_safety,
    source_stock,
    source_demand,
    source_safety,
    lead_time
):

    destination_required = ceil(
        destination_demand * lead_time
        + destination_safety
    )

    source_required = ceil(
        source_demand * lead_time
        + source_safety
    )

    shortage = max(
        0,
        destination_required - destination_stock
    )

    surplus = max(
        0,
        source_stock - source_required
    )

    transfer_quantity = min(shortage, surplus)

    if shortage == 0:
        decision = "NO_TRANSFER_REQUIRED"

    elif transfer_quantity > 0:
        decision = "TRANSFER_RECOMMENDED"

    else:
        decision = "SUPPLIER_REPLENISHMENT_REQUIRED"

    return {
        "destination_shortage": shortage,
        "source_surplus": surplus,
        "recommended_transfer": transfer_quantity,
        "remaining_shortage": shortage - transfer_quantity,
        "decision": decision,
        "manager_approval_required": transfer_quantity > 0,
        "inventory_modified": False
    }
