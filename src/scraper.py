from statistics import mean
from matplotlib import pyplot as plt
import requests
import pandas as pd

url = "https://api.worldbank.org/v2/country/IRN;DEU;USA;CHN;JPN/indicator/NY.GDP.MKTP.KD.ZG?format=json&date=2015:2024&per_page=1000&utm_source=chatgpt.com"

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

df = pd.DataFrame(data[1])
# Extract nested data
df['country_name'] = df['country'].apply(
    lambda x: x['value']
)

df['country_code'] = df['country'].apply(
    lambda x: x['id']
)

df['indicator_name'] = df['indicator'].apply(
    lambda x: x['value']
)

# Data cleaning
df = df.dropna(subset=['value'])

# Select useful columns
df = df[
    ['country_name', 'country_code', 'date', 'value']
]

# Sort data
df['date'] = df['date'].astype(int)

df = df.sort_values(
    by=['country_name', 'date']
)

# print(df.head(10))
# print(df.info())
# print(df.describe())


print(df['country_name'].nunique())
df.sort_values(by=['date', 'value'],ascending=False,inplace=True)
print(df.head(10))
meanOfGDP = df.groupby(['country_name','date'])['value'].mean().sort_values(ascending=False)
print(meanOfGDP.head(10))


dfIran = df[df['country_code'] == 'IR'].copy()
print(dfIran.info())
dfIran.dropna(subset=['value'], inplace=True)
dfIranSoreted = dfIran.sort_values(by=['date'], ascending=True)
print(dfIranSoreted.head(10))


dfIranSoreted['gdp_growth_rate'] = dfIranSoreted['value'].pct_change() *100

print(dfIranSoreted.head(10))

df = df.sort_values(
    by=['country_code', 'date'],
    ascending=[True, True]
).copy()

df['gdp_growth_rate'] = (
    df.groupby('country_code')['value']
    .pct_change(fill_method=None) * 100
)
print(df.sort_values(by=['country_name'], ascending=True).head(10))
plt.figure(figsize=(12, 6))

plt.plot(
    dfIranSoreted['date'],
    dfIranSoreted['gdp_growth_rate'],
    marker='o',
    linewidth=2,
    label='Iran GDP Growth'
)

plt.title('Iran GDP Growth Rate (2015-2024)')
plt.xlabel('Year')
plt.ylabel('GDP Growth Rate (%)')

plt.axhline(y=0, linestyle='--', alpha=0.5)

plt.grid(True, alpha=0.3)
plt.legend()
plt.xticks(dfIranSoreted['date'])

plt.tight_layout()
plt.show()