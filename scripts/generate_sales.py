
from pathlib import Path

import pandas as pd
import numpy as np


rng = np.random.default_rng(42)

dates = pd.date_range(
    end=pd.Timestamp.today().normalize(),
    periods=365
)

warehouse_demand = {
    1: 12,
    2: 18,
    3: 9
}

records = []

for warehouse_id, demand in warehouse_demand.items():

    for date in dates:

        weekend_factor = (
            1.3 if date.dayofweek >= 5 else 1.0
        )

        seasonal_factor = (
            1.4 if date.month in [11, 12] else 1.0
        )

        sales = rng.poisson(
            demand * weekend_factor * seasonal_factor
        )

        records.append({
            "date": date.strftime("%Y-%m-%d"),
            "product_id": 1,
            "warehouse_id": warehouse_id,
            "units_sold": int(sales)
        })


data = pd.DataFrame(records)

Path("data").mkdir(exist_ok=True)

data.to_csv(
    "data/historical_sales.csv",
    index=False
)

print("Historical sales generated successfully!")
print("Total records:", len(data))
print(data.head())
