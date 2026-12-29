
import pandas as pd
import numpy as np

# Load the stock market dataset
df = pd.read_csv(
    "stock_market_combined_available.csv"
)

# Display first five rows
print("\nFIRST FIVE ROWS")
print(df.head())

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Display column information
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())



# STEP 2: CHECK DUPLICATE RECORDS

print("\nDUPLICATE ANALYSIS")

# Check complete duplicate rows
print("Total duplicate rows:", df.duplicated().sum())

# Check duplicate stock-date combinations
print(
    "Duplicate stock and date records:",
    df.duplicated(
        subset=["Symbol", "Date"]
    ).sum()
)


# STEP 3: DATE AND COMPANY ANALYSIS

# Convert Date into datetime format
df["Date"] = pd.to_datetime(df["Date"])

print("\nDATE RANGE")

print("Start Date:", df["Date"].min())
print("End Date:", df["Date"].max())

print("\nTOTAL COMPANIES")

print(df["Symbol"].nunique())

print("\nCOMPANY NAMES")

print(df["Symbol"].unique())

print("\nSERIES TYPES")

print(df["Series"].value_counts())





# STEP 4: DATA QUALITY VALIDATION

print("\n--- DATA QUALITY CHECK ---")

# Check incorrect OHLC relationships
invalid_prices = df[
    (df["High"] < df["Low"]) |
    (df["High"] < df["Open"]) |
    (df["High"] < df["Close"]) |
    (df["Low"] > df["Open"]) |
    (df["Low"] > df["Close"])
]

print("Invalid OHLC records:", len(invalid_prices))


# Check zero or negative prices
price_columns = ["Open", "High", "Low", "Close"]

invalid_price_values = (
    df[price_columns] <= 0
).any(axis=1)

print(
    "Records with zero or negative prices:",
    invalid_price_values.sum()
)


# Check negative trading volume
print(
    "Negative volume records:",
    (df["Volume"] < 0).sum()
)


# Check missing-value percentage
print("\nMISSING VALUE PERCENTAGE")

missing_percentage = (
    df.isnull().mean() * 100
).round(2)

print(missing_percentage)


# ==================================
# STEP 5: DATA CLEANING
# ==================================

print("\n--- STARTING DATA CLEANING ---")

# Create a separate copy
df_clean = df.copy()

# Convert Date into datetime format
df_clean["Date"] = pd.to_datetime(
    df_clean["Date"],
    errors="coerce"
)

# Remove extra spaces from text columns
df_clean["Symbol"] = df_clean["Symbol"].str.strip()
df_clean["Series"] = df_clean["Series"].str.strip()

# Sort data by company and date
df_clean = df_clean.sort_values(
    by=["Symbol", "Date"]
).reset_index(drop=True)

# Check data types after cleaning
print("\nUPDATED DATA TYPES")
print(df_clean.dtypes)

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df_clean.isnull().sum())

# Save cleaned dataset
import os

os.makedirs("cleaned_data", exist_ok=True)

df_clean.to_csv(
    "cleaned_data/stock_market_cleaned.csv",
    index=False
)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")

print("Final Shape:", df_clean.shape)

