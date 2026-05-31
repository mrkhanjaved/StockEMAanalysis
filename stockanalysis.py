import pandas as pd
import datetime as dt
import yfinance as yf
interval = "1d"
def fetch_ema_data(ticker):
    """Fetch price and EMA data for given ticker."""

    data = yf.Ticker(ticker).history(period="max", interval=interval)
    close = data["Close"]

    # Compute EMAs
    data["20 EMA"] = close.ewm(span=20, adjust=False).mean()
    data["50 EMA"] = close.ewm(span=50, adjust=False).mean()
    data["200 EMA"] = close.ewm(span=200, adjust=False).mean()
    data["LTP"] = close

    return data

def file_name():
    if interval == "1wk":
        intv = "Weekly_"

    elif interval == "1d":
        intv = "Daily_"

    elif interval == "1m":
        intv = "Monthly_"

    else:
        intv = "none"

    d = dt.date.today()
    extension = ".xlsx"
    excel_file = intv + str(d) + extension

    return excel_file
def analyze_ema(df, ema_col, look_ahead=30, near_threshold=5, future_gain=5):
    """Analyze how stock moves after touching a given EMA."""
    df = df.copy()
    df.dropna(subset=[ema_col, "LTP"], inplace=True)

    # Identify near-EMA points
    df["PctDiff"] = ((df["LTP"] - df[ema_col]) / df[ema_col]) * 100
    df["Near_EMA"] = df["PctDiff"].apply(lambda x: "Yes" if -near_threshold <= x <= near_threshold else "No")

    total_near = (df["Near_EMA"] == "Yes").sum()
    total_upward = 0

    for i in range(len(df) - look_ahead):
        if df.iloc[i]["Near_EMA"] == "Yes":
            current_price = df.iloc[i]["LTP"]
            future_price = df.iloc[i + look_ahead]["LTP"]
            price_change_pct = ((future_price - current_price) / current_price) * 100
            if price_change_pct >= future_gain:
                total_upward += 1

    success_rate = round((total_upward / total_near * 100), 2) if total_near > 0 else 0
    latest_ema = round(df[ema_col].iloc[-1], 2)
    latest_ltp = round(df["LTP"].iloc[-1], 2)
    pct_diff_latest = round(((latest_ltp - latest_ema) / latest_ema) * 100, 2)

    return {
        "Latest EMA": latest_ema,
        "% Diff": pct_diff_latest,
        "Total Near": total_near,
        "Total Upward": total_upward,
        "Success Rate": success_rate,
        "Latest LTP": latest_ltp
    }
