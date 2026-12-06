
from pathlib import Path

import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


DATA_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "historical_sales.csv"
)


def forecast_demand(product_id, warehouse_id):

    if not DATA_PATH.exists():
        raise ValueError("Historical sales file not found")

    data = pd.read_csv(DATA_PATH)

    data = data[
        (data["product_id"] == product_id)
        & (data["warehouse_id"] == warehouse_id)
    ].copy()

    if len(data) < 60:
        raise ValueError("Insufficient historical sales data")

    data["date"] = pd.to_datetime(data["date"])

    data = data.sort_values("date")

    data["day_of_week"] = data["date"].dt.dayofweek
    data["month"] = data["date"].dt.month

    features = ["day_of_week", "month"]

    X = data[features]
    y = data["units_sold"]

    # Chronological training and testing split
    split = int(len(data) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    baseline_mae = mean_absolute_error(
        y_test,
        [y_train.mean()] * len(y_test)
    )

    # Retrain using all available historical data
    model.fit(X, y)

    future_dates = pd.date_range(
        start=data["date"].max() + pd.Timedelta(days=1),
        periods=7
    )

    future_data = pd.DataFrame({
        "day_of_week": future_dates.dayofweek,
        "month": future_dates.month
    })

    future_predictions = model.predict(future_data)

    forecast = []

    for date, prediction in zip(
        future_dates,
        future_predictions
    ):

        forecast.append({
            "date": date.strftime("%Y-%m-%d"),
            "predicted_demand": round(float(prediction), 2)
        })

    return {
        "product_id": product_id,
        "warehouse_id": warehouse_id,
        "model": "Random Forest Regressor",
        "forecast_period": "7 days",
        "predicted_total_demand": round(
            float(future_predictions.sum()), 2
        ),
        "average_daily_demand": round(
            float(future_predictions.mean()), 2
        ),
        "model_mae": round(float(mae), 2),
        "baseline_mae": round(float(baseline_mae), 2),
        "data_source": "Synthetic historical sales",
        "daily_forecast": forecast
    }
