
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Create Sales Dataset
data = {
    "Order_ID": list(range(101, 116)),
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15"
    ],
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
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Sugar", "TV",
        "Jacket", "Oil", "Mouse", "Tshirt", "Tea"
    ],
    "Units_Sold": [
        2, 5, np.nan, 3, 4, 6, 2, 5, 10,
        1, 3, 8, 4, 6, 7
    ],
    "Unit_Price": [
        50000, 800, 100, 15000, 1200,
        50, 20000, np.nan, 60, 30000,
        2500, 150, 500, 700, 200
    ]
}

df = pd.DataFrame(data)

# Add 2 Duplicate Rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("===== ORIGINAL DATA =====")
print(df)

# Remove Duplicate Rows
df = df.drop_duplicates()

# Handle Missing Values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Calculate Total Sales using Series
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units.mul(price)

print("\n===== CLEANED DATA =====")
print(df)

# Filtering using loc
print("\n===== NORTH REGION =====")
print(df.loc[df["Region"] == "North"])

# Filtering using iloc
print("\n===== FIRST FIVE RECORDS =====")
print(df.iloc[:5])

# Group by Region
print("\n===== REGION WISE SUMMARY =====")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Orders=("Order_ID", "count")
)

print(region_summary)

# Group by Category
print("\n===== CATEGORY WISE SUMMARY =====")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Orders=("Order_ID", "count")
)

print(category_summary)

# Statistical Description
print("\n===== DATA DESCRIPTION =====")
print(df.describe())

# Save Cleaned Data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned Data Saved Successfully!")
