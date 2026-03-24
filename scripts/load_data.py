import yfinance as yf
import pandas as pd

# Load Bitcoin data
data = yf.download("BTC-USD", start="2020-01-01", end="2024-01-01")

# Show first 5 rows
print("First 5 rows:")
print(data.head())

# Show last 5 rows
print("\nLast 5 rows:")
print(data.tail())

# Check structure
print("\nDataset Info:")
print(data.info())