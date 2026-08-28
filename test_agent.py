import pandas as pd

df = pd.read_csv("data/sales.csv")

print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nProducts:")
print(df["product"].nunique())

print("\nCategories:")
print(df["category"].unique())