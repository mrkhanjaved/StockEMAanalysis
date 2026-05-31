import pandas as pd
import yfinance as yf
import datetime
import csv
import time

start = time.time()

# Read input
df = pd.read_csv('lateststocklist.csv')
symbols = df['SYMBOL']
names = df['NAME OF COMPANY']

# Prepare date range (currently unused but can be kept for future use)
start_date = datetime.date.today() - datetime.timedelta(days=365)
end_date = datetime.date.today()

# Open output file
with open("lateststocklistwithmarketcapital.csv", 'w', newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Symbol", "Name of Company", "Market Capital"])

    for symbol, name in zip(symbols, names):
        try:
            ticker = yf.Ticker(symbol)
            history = ticker.history(period="12mo")

            if history.empty:
                print(f"No historical data for {symbol}")
                continue

            last_close = round(history["Close"].iloc[-1], 3)

            shares_outstanding = ticker.info.get('sharesOutstanding')
            if not shares_outstanding:
                print(f"No sharesOutstanding info for {symbol}")
                continue

            market_cap = (last_close * shares_outstanding) / 1e7  # Convert to Crores
            writer.writerow([symbol, name, round(market_cap, 2)])

            print(f"Processed: {name}")

        except Exception as e:
            print(f"Error with {symbol}: {e}")

# Execution time
end = time.time()
elapsed_time = round(end - start, 3)
print(f'Execution time: {elapsed_time} seconds ({round(elapsed_time / 60, 2)} minutes)')
