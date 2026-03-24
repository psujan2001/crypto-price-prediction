import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Load Bitcoin data
data = yf.download("BTC-USD", start="2020-01-01", end="2024-01-01")

# Summary statistics
print("Summary Statistics:")
print(data.describe())

# Plot closing price
plt.figure(figsize=(10,5))
plt.plot(data['Close'], label='BTC-USD Close')
plt.title("Bitcoin Price Over Time")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.legend()
plt.show()