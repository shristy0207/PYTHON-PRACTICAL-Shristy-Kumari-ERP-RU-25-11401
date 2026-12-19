
# Name:
# Roll No:
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Creating sales dataset
data = {
    "Order_ID": range(1, 16),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],
    "Product": [
        "Mobile", "Shirt", "Rice", "Laptop", "Shoes",
        "Wheat", "Tablet", "Jeans", "Sugar", "Camera",
        "Jacket", "Oil", "Phone", "Tshirt", "Pulses"
    ],
    "Units_Sold": [
        2, 5, np.nan, 1, 3,
        4, 2, 6, 3, 2,
        5, 4, 1, 3, 2
    ],
    "Unit_Price": [
        15000, 800, 60, 45000, 1200,
        20000, 900, 55, 42000, 1300,
        16000, np.nan, 70, 1100, 500
    ]
}

df = pd.DataFrame(data)

# Adding two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]],
               ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)

# Removing duplicates
df = df.drop_duplicates()

# Handling missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculating total sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n--- CLEANED DATA ---")
print(df)

# Filtering using loc
print("\n--- NORTH REGION DATA ---")
print(df.loc[df["Region"] == "North"])

# Filtering using iloc
print("\n--- FIRST FIVE RECORDS ---")
print(df.iloc[:5])

# Grouping by Region
print("\n--- REGION WISE SALES ---")
print(
    df.groupby("Region")["Total_Sales"]
    .agg(["sum", "mean", "count"])
)

# Grouping by Category
print("\n--- CATEGORY WISE SALES ---")
print(
    df.groupby("Category")["Total_Sales"]
    .agg(["sum", "mean", "count"])
)

# Statistical summary
print("\n--- DATA DESCRIPTION ---")
print(df.describe())

print("\nData Cleaning Completed!")
