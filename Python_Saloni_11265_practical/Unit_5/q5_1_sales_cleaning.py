# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

# make sure files are created in the same folder as this program
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------- Step 1: create DataFrame (with NaN and 2 duplicate rows) ----------
data = [
    [1001, "2026-01-05", "North", "Electronics", "Laptop", 2, 55000],
    [1002, "2026-01-07", "South", "Electronics", "Mobile", 5, 15000],
    [1003, "2026-01-10", "East", "Furniture", "Chair", 10, 2500],
    [1004, "2026-01-12", "West", "Furniture", "Table", np.nan, 6000],
    [1005, "2026-01-15", "North", "Stationery", "Notebook", 100, 40],
    [1006, "2026-01-18", np.nan, "Electronics", "Tablet", 3, 20000],
    [1007, "2026-01-20", "South", "Stationery", "Pen", 200, 10],
    [1008, "2026-01-22", "East", np.nan, "Monitor", 4, 9000],
    [1009, "2026-01-25", "West", "Electronics", "Mobile", 6, np.nan],
    [1010, "2026-01-28", "North", "Furniture", "Sofa", 1, 30000],
    [1011, "2026-02-02", "South", "Stationery", "Notebook", 150, 40],
    [1012, "2026-02-05", "East", "Electronics", "Laptop", 1, 55000],
    [1013, "2026-02-08", "West", "Furniture", "Chair", 8, 2500],
    [1014, "2026-02-10", "North", "Electronics", "Mobile", np.nan, 15000],
    [1015, "2026-02-14", "South", "Furniture", "Table", 3, 6000],
    [1003, "2026-01-10", "East", "Furniture", "Chair", 10, 2500],      # duplicate
    [1007, "2026-01-20", "South", "Stationery", "Pen", 200, 10],       # duplicate
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("Original data shape:", df.shape)
print("\nMissing values in each column:")
print(df.isnull().sum())
print("\nNumber of duplicate rows:", df.duplicated().sum())

# ---------- Step 2: remove duplicates ----------
df = df.drop_duplicates()
print("\nShape after removing duplicates:", df.shape)

# ---------- Step 3: fill missing values ----------
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())     # numeric -> median
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])                # text -> mode
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nMissing values after cleaning:", df.isnull().sum().sum())

# ---------- Step 4: Total_Sales using Series arithmetic (aligned on Order_ID index) ----------
df = df.set_index("Order_ID")
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price     # Pandas aligns both Series by index automatically

print("\nCleaned data:")
print(df)

# ---------- Step 5: selecting data with loc and iloc ----------
print("\nloc  -> Order 1005 full row:")
print(df.loc[1005])

print("\nloc  -> Products with Total_Sales above 50000:")
print(df.loc[df["Total_Sales"] > 50000, ["Product", "Region", "Total_Sales"]])

print("\niloc -> first 3 rows, first 4 columns:")
print(df.iloc[0:3, 0:4])

# ---------- Step 6: grouped summaries ----------
print("\nSales summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nSales summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

# ---------- Step 7: describe ----------
print("\nStatistical description:")
print(df.describe())

# save the cleaned data
df.to_csv("cleaned_sales.csv")
print("\ncleaned_sales.csv saved.")
