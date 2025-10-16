import pandas as pd

url = "https://people.sc.fsu.edu/~jburkardt/data/csv/hw_200.csv"
dataframe = pd.read_csv(url)
print(dataframe.head())
