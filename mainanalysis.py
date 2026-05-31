from stockanalysis import fetch_ema_data, analyze_ema, file_name
import pandas as pd

# Read company data
company_df = pd.read_csv("lateststocklistwithmarketcapital.csv")
company_df["Ticker"] = company_df["Symbol"].str.upper()

# Data containers for each EMA
summary_20 = []
summary_50 = []
summary_200 = []

for idx, row in company_df.iterrows():
    ticker = row["Ticker"]
    company_name = row["Name of Company"]
    market_cap = row["Market Capital"]

    print(f"\n📈 Processing {ticker} ({company_name}) ...")

    try:
        df = fetch_ema_data(ticker)

        for span, summary_list in [(20, summary_20), (50, summary_50), (200, summary_200)]:
            ema_col = f"{span} EMA"
            result = analyze_ema(df, ema_col)

            summary_list.append({
                "Symbol": row["Symbol"],
                "Company Name": company_name,
                "Market Capital": market_cap,
                "Latest LTP": result["Latest LTP"],
                f"Latest {span} EMA": result["Latest EMA"],
                f"% Diff {span} EMA": result["% Diff"],
                f"Total Near {span} EMA": result["Total Near"],
                f"Total Upward {span} EMA": result["Total Upward"],
                f"Success Rate {span} EMA": result["Success Rate"]
            })

    except Exception as e:
        print(f"⚠️ Skipping {ticker} due to error: {e}")

# Convert to DataFrames
df_20 = pd.DataFrame(summary_20)
df_50 = pd.DataFrame(summary_50)
df_200 = pd.DataFrame(summary_200)

# Save all to one Excel file (multiple sheets)
excel_file = file_name()
with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
    df_20.to_excel(writer, sheet_name="20 EMA Analysis", index=False)
    df_50.to_excel(writer, sheet_name="50 EMA Analysis", index=False)
    df_200.to_excel(writer, sheet_name="200 EMA Analysis", index=False)

print(f"\n✅ Final multi-sheet summary saved to: {excel_file}")
print("Sheets: 20 EMA Analysis, 50 EMA Analysis, 200 EMA Analysis")
