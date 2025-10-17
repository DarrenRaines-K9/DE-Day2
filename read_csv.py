import pandas as pd


def read_csv():
    url = "color_srgb.csv"

    colors = pd.read_csv(url)
    print(colors.head())  # Display the first few rows of the dataframe


read_csv()
