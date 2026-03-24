import yfinance as yf
import pandas as pd

# Load Bitcoin dataset
data = yf.download("BTC-USD", start="2020-01-01", end="2024-01-01")

# Show first 5 rows
print("First 5 rows:")
print(data.head())
# Check dataset shape (rows, columns)
print("\nDataset Shape:")
print(data.shape)

# Check data types and structure
print("\nDataset Info:")
print(data.info())

# Summary statistics
print("\nSummary Statistics:")
print(data.describe())

import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
plt.plot(data['Close'])
plt.title("Bitcoin Price Over Time")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.show()

data['Close'].hist(bins=50)
plt.title("Distribution of Bitcoin Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

data['Returns'] = data['Close'].pct_change()

plt.figure(figsize=(10,5))
plt.plot(data['Returns'])
plt.title("Bitcoin Daily Returns (Volatility)")
plt.xlabel("Date")
plt.ylabel("Returns")
plt.show()

plt.figure(figsize=(10,5))
plt.plot(data['Close'])
plt.title("Bitcoin Price Over Time")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.show()

data['Close'].hist(bins=50)
plt.title("Distribution of Bitcoin Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

import seaborn as sns

# Fix column names (important because yours are multi-level)
data.columns = data.columns.droplevel(1)

# Correlation heatmap
plt.figure(figsize=(8,6))
sns.heatmap(data.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()

import mplfinance as mpf
import pandas as pd

# Create a separate dataframe for candlestick
data_candle = data.copy()

# If columns are multi-level, flatten them
if isinstance(data_candle.columns, pd.MultiIndex):
    data_candle.columns = data_candle.columns.droplevel(1)

# Keep only OHLCV columns
data_candle = data_candle[['Open', 'High', 'Low', 'Close', 'Volume']]

# Plot last 100 rows for clarity
mpf.plot(
    data_candle.tail(100),
    type='candle',
    style='charles',
    volume=True,
    title='Bitcoin Candlestick Chart'
)


# =========================================================
# STEP 4: DATA QUALITY ANALYSIS
# =========================================================

import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. CHECK MISSING VALUES
# ---------------------------------------------------------
print("\n===== Missing Values =====")
missing_values = data.isnull().sum()
print(missing_values)

# ---------------------------------------------------------
# 2. CHECK DUPLICATE RECORDS
# ---------------------------------------------------------
print("\n===== Duplicate Records =====")
duplicates = data.duplicated().sum()
print("Number of duplicate rows:", duplicates)

# ---------------------------------------------------------
# 3. DETECT OUTLIERS (Using Returns)
# ---------------------------------------------------------
print("\n===== Outlier Detection (Extreme Returns) =====")

# Ensure Returns column exists
if 'Returns' not in data.columns:
    data['Returns'] = data['Close'].pct_change()

# Identify extreme price changes (>10%)
outliers = data[abs(data['Returns']) > 0.1]

print("Number of outliers:", len(outliers))
print(outliers[['Close', 'Returns']].head())

# ---------------------------------------------------------
# 4. VISUALIZE OUTLIERS USING BOXPLOT
# ---------------------------------------------------------
plt.figure(figsize=(8,4))
sns.boxplot(x=data['Returns'])
plt.title("Outliers in Bitcoin Returns")
plt.show()


# =========================================================
# STEP 5: FEATURE RELATIONSHIPS & ANALYSIS
# =========================================================

import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. SCATTER PLOT: PRICE vs VOLUME
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
plt.scatter(data['Volume'], data['Close'], alpha=0.5)
plt.title("Price vs Volume")
plt.xlabel("Volume")
plt.ylabel("Price")
plt.show()

# ---------------------------------------------------------
# 2. CORRELATION HEATMAP (RECAP)
# ---------------------------------------------------------
plt.figure(figsize=(8,6))
sns.heatmap(data.corr(), annot=True, cmap='coolwarm')
plt.title("Feature Correlation Heatmap")
plt.show()

# ---------------------------------------------------------
# 3. MOVING AVERAGE (TREND INDICATOR)
# ---------------------------------------------------------
data['MA_7'] = data['Close'].rolling(window=7).mean()
data['MA_30'] = data['Close'].rolling(window=30).mean()

plt.figure(figsize=(10,5))
plt.plot(data['Close'], label='Close Price')
plt.plot(data['MA_7'], label='7-Day MA')
plt.plot(data['MA_30'], label='30-Day MA')
plt.title("Price with Moving Averages")
plt.legend()
plt.show()

# ---------------------------------------------------------
# 4. VOLUME vs RETURNS (RELATIONSHIP)
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
plt.scatter(data['Volume'], data['Returns'], alpha=0.5)
plt.title("Volume vs Returns")
plt.xlabel("Volume")
plt.ylabel("Returns")
plt.show()