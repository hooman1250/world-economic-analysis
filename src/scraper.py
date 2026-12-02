import requests
import pandas as pd
url = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD"

params = {
    "format": "json",
    "date": "2015:2024",
    "per_page": 20000
}

response = requests.get(
    url,
    params=params,
    timeout=30
)

response.raise_for_status()

data = response.json()

print(data[0])
print(data[1][:5])
df = pd.DataFrame(data[1])
print(df.head().to_string())
print(df.info())
print(df.describe())
print(df.describe(include='all'))