import pandas as pd
import requests
from io import StringIO


def read_csv_from_url():
    url = "https://people.sc.fsu.edu/~jburkardt/data/csv/airtravel.csv"

    response = requests.get(url)
    response.raise_for_status()  # Ensure we notice bad responses
    airtravel_data = pd.read_csv(StringIO(response.text))

    print(airtravel_data.head())  # Display the first few rows


read_csv_from_url()
