import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Load cleaned stock market dataset

df = pd.read_csv("cleaned_data/stock_market_cleaned.csv")

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Sort data by stock symbol and date
df = df.sort_values(
    by=["Symbol", "Date"]
).reset_index(drop=True)

print("Dataset loaded successfully!")
print(df.head())
print("Dataset Shape:", df.shape)


# Calculate Daily Stock Returns

df["Daily_Return"] = (
    df.groupby("Symbol")["Close"]
    .pct_change(fill_method=None) * 100
)

print("\nDaily Stock Returns:")
print(df[["Date", "Symbol", "Close", "Daily_Return"]].head(10))


# Calculate 20-day Moving Average

df["MA_20"] = (
    df.groupby("Symbol")["Close"]
    .transform(lambda x: x.rolling(window=20).mean())
)

# Calculate 50-day Moving Average

df["MA_50"] = (
    df.groupby("Symbol")["Close"]
    .transform(lambda x: x.rolling(window=50).mean())
)

print("\nMoving Average Analysis:")

print(
    df[["Date", "Symbol", "Close", "MA_20", "MA_50"]].tail(10)
)

# Calculate Monthly Stock Returns

df["YearMonth"] = df["Date"].dt.to_period("M")

monthly = (
    df.groupby(["Symbol", "YearMonth"])["Close"]
    .last()
    .reset_index(name="Month_End_Close")
)

monthly["Monthly_Return"] = (
    monthly.groupby("Symbol")["Month_End_Close"]
    .pct_change(fill_method=None) * 100
)

print("\nMonthly Stock Returns:")
print(monthly.head(10))

# Create output folder

os.makedirs("cleaned_data", exist_ok=True)

# Save daily financial analysis

df.to_csv(
    "cleaned_data/stock_market_with_metrics.csv",
    index=False
)

# Save monthly returns

monthly["YearMonth"] = monthly["YearMonth"].astype(str)

monthly.to_csv(
    "cleaned_data/s02_monthly_stock_returns.csv",
    index=False
)

print("\nFinancial Analysis Files Saved Successfully!")


# Stock Closing Price Visualization

stock = df[df["Symbol"] == "ADANIPORTS"].copy()

plt.figure(figsize=(12, 6))

plt.plot(
    stock["Date"],
    stock["Close"],
    label="Closing Price"
)

plt.title("ADANIPORTS Stock Closing Price Trend")
plt.xlabel("Date")
plt.ylabel("Closing Price (₹)")
plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig("cleaned_data/s07_adan iports_stock_trend.png")
plt.show()


# 2. Daily Returns Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Daily_Return"].dropna(),
    bins=100
)

plt.title("Distribution of Daily Stock Returns")
plt.xlabel("Daily Return (%)")
plt.ylabel("Frequency")

plt.grid(True)
plt.tight_layout()

plt.savefig("cleaned_data/s06_daily_returns_distribution.png")

plt.show()


# Daily Returns Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Daily_Return"].dropna(),
    bins=100
)

plt.title("Distribution of Daily Stock Returns")
plt.xlabel("Daily Return (%)")
plt.ylabel("Frequency")

plt.grid(True)
plt.tight_layout()

plt.savefig("cleaned_data/s06_daily_returns_distribution.png")

plt.show()


# Improved Daily Returns Distribution

returns = df["Daily_Return"].dropna()

lower = returns.quantile(0.01)
upper = returns.quantile(0.99)

filtered_returns = returns[
    (returns >= lower) & (returns <= upper)
]

plt.figure(figsize=(10, 6))

plt.hist(filtered_returns, bins=100)

plt.title("Daily Stock Returns Distribution (1st–99th Percentile)")
plt.xlabel("Daily Return (%)")
plt.ylabel("Frequency")

plt.grid(True)
plt.tight_layout()

plt.savefig("cleaned_data/s06_daily_returns_distribution.png")
plt.show()


# Moving Average Visualization

stock = df[df["Symbol"] == "ADANIPORTS"].copy()

plt.figure(figsize=(12, 6))

plt.plot(stock["Date"], stock["Close"], label="Closing Price")
plt.plot(stock["Date"], stock["MA_20"], label="20-Day Moving Average")
plt.plot(stock["Date"], stock["MA_50"], label="50-Day Moving Average")

plt.title("ADANIPORTS - Moving Average Analysis")
plt.xlabel("Date")
plt.ylabel("Stock Price (₹)")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("cleaned_data/s07_adaniports_moving_average.png")
plt.show()