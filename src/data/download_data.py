from pathlib import Path

import yfinance as yf
import pandas as pd

def download_stock_data(ticker,start_date,end_date):

    print(f"Downloading data for {ticker}...")

    stock=yf.download(
        tickers=ticker,
        start=start_date,
        end=end_date,
        progress=False,
        auto_adjust=True)

    if stock.empty:
        raise ValueError(
            f" No data found for {ticker}. "
            "Check the ticker and date range."
        )

    # Flatten the column if necessary
    if isinstance(stock.columns,pd.MultiIndex):
        stock.columns=stock.columns.get_level_values(0)

    stock.index.name="Date"

    # Create output folder.
    output_dir=Path("data/raw")
    output_dir.mkdir(parents=True,exist_ok=True)

    # Save the downloaded data.
    output_file=output_dir/f"{ticker}.csv"

    stock.to_csv(output_file)

    print(f"Data saved to {output_file}.")

    return stock

if __name__=="__main__":
    data=download_stock_data(
        ticker="AAPL",
        start_date="2020-01-01",
        end_date="2026-12-01"
    )

    print(data.head())
    print(data.tail())