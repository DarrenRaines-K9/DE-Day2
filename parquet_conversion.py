import pandas as pd


def parquet_conversion():
    # Step 1: Read the CSV file
    dataframe = pd.read_csv("color_srgb.csv")

    # Step 2 & 3: Convert to parquet and save it
    dataframe.to_parquet("color_srgb.csv.parquet")

    # Step 4: Verify it worked by reading the parquet file back
    dataframe_check = pd.read_parquet("color_srgb.csv.parquet")
    print(dataframe_check.head())  # Shows the first 5 rows


parquet_conversion()
