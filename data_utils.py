
import pandas as pd


# DISPLAY PRODUCT DATA

def display_data(data):

    df = pd.DataFrame(data)

    print("\n========== GLAMSPHERE PRODUCTS ==========\n")
    print(df.to_string(index=False))

    return df


# DISPLAY PRODUCT SUMMARY

def display_summary(df):

    print("\n========== PRODUCT SUMMARY ==========\n")

    print("Total Products:", len(df))
    print("Unique Product IDs:", df["product_id"].nunique())
    print("Total Brands:", df["brand"].nunique())
    print("Total Categories:", df["category"].nunique())

    print("Average Original Price:",
          round(df["original_price"].mean(), 2))

    print("Average Selling Price:",
          round(df["selling_price"].mean(), 2))

    print("Average Rating:",
          round(df["rating"].mean(), 2))

    print("\nProducts by Category:")
    print(df["category"].value_counts())

    print("\nProducts by Brand:")
    print(df["brand"].value_counts())

    print("\nDuplicate Product Combinations:",
          df.duplicated(
              subset=["brand", "product_name", "category", "shade"]
          ).sum())

import pandas as pd


# DISPLAY PRODUCT DATA

def display_data(data):

    df = pd.DataFrame(data)

    print("\n========== GLAMSPHERE PRODUCTS ==========\n")
    print(df.to_string(index=False))

    return df


# DISPLAY PRODUCT SUMMARY

def display_summary(df):

    print("\n========== PRODUCT SUMMARY ==========\n")

    print("Total Products:", len(df))
    print("Unique Product IDs:", df["product_id"].nunique())
    print("Total Brands:", df["brand"].nunique())
    print("Total Categories:", df["category"].nunique())

    print("Average Original Price:",
          round(df["original_price"].mean(), 2))

    print("Average Selling Price:",
          round(df["selling_price"].mean(), 2))

    print("Average Rating:",
          round(df["rating"].mean(), 2))

    print("\nProducts by Category:")
    print(df["category"].value_counts())

    print("\nProducts by Brand:")
    print(df["brand"].value_counts())

    print("\nDuplicate Product Combinations:",
          df.duplicated(
              subset=["brand", "product_name", "category", "shade"]
          ).sum())
