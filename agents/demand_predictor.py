
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LinearRegression


def demand_prediction_agent(file_path, days_to_predict=7):

    df = pd.read_csv(file_path)

    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")

    # Calculate total sales for each day
    daily_sales = df.groupby("Date")["Sales"].sum().reset_index()

    # Prepare training data
    daily_sales["Day"] = np.arange(len(daily_sales))

    X = daily_sales[["Day"]]
    y = daily_sales["Sales"]

    # Train the ML model
    model = LinearRegression()
    model.fit(X, y)

    # Predict future demand
    future_days = np.arange(
        len(daily_sales),
        len(daily_sales) + days_to_predict
    )

    predictions = model.predict(
        pd.DataFrame({"Day": future_days})
    )

    predictions = np.maximum(predictions, 0)

    future_dates = pd.date_range(
        start=daily_sales["Date"].max() + pd.Timedelta(days=1),
        periods=days_to_predict
    )

    forecast = pd.DataFrame({
        "Date": future_dates,
        "Predicted_Sales": predictions.round(2)
    })

    print("\n FUTUREPULSE AI - DEMAND PREDICTION REPORT\n")
    print(forecast.to_string(index=False))

    print("\nAverage Predicted Demand:",
          round(predictions.mean(), 2))

    return forecast


if __name__ == "__main__":
    file_path = Path(__file__).resolve().parent.parent / "data" / "sales.csv"

    demand_prediction_agent(file_path)
