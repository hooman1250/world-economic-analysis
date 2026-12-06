
import requests
import pandas as pd
import matplotlib.pyplot as plt

url = (
    "https://api.worldbank.org/v2/country/"
    "IRN;DEU;USA;CHN;JPN/indicator/"
    "NY.GDP.MKTP.KD.ZG"
)

params = {
    "format": "json",
    "date": "2015:2024",
    "per_page": 1000
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

data = response.json()
df = pd.DataFrame(data[1])

df['id'] = df['country'].apply(lambda x: x['id'])
df['country_name'] = df['country'].apply(lambda x: x['value'])

cleanDF = df[['id', 'country_name', 'date', 'value']].copy()

cleanDF = cleanDF.dropna(subset=['value'])
cleanDF['date'] = cleanDF['date'].astype(int)

cleanDF = cleanDF.sort_values(
    by=['country_name', 'date']
)

# Average real GDP growth by country
meanGDP = (
    cleanDF.groupby('country_name')['value']
    .mean()
    .sort_values(ascending=False)
)

print("Average GDP Growth:")
print(meanGDP)
# Plot each country separately
plt.figure(figsize=(12, 6))

for country in cleanDF['country_name'].unique():

    country_df = cleanDF[
        cleanDF['country_name'] == country
    ]

    plt.plot(
        country_df['date'],
        country_df['value'],
        marker='o',
        linewidth=2,
        label=country
    )

plt.title('Real GDP Growth Rate (2015-2024)')
plt.xlabel('Year')
plt.ylabel('Real GDP Growth (%)')

plt.axhline(y=0, linestyle='--', alpha=0.5)

plt.grid(True, alpha=0.3)
plt.legend()
plt.xticks(range(2015, 2025))
plt.tight_layout()
plt.show()


# 1. Average GDP Growth
meanGDP = (
    cleanDF.groupby('country_name')['value']
    .mean()
    .sort_values(ascending=False)
)

print("\n1. Average GDP Growth:")
print(meanGDP)

print("\nHighest Average Growth:")
print(meanGDP.head(1))


# 2. GDP Growth Volatility
growthVolatility = (
    cleanDF.groupby('country_name')['value']
    .std()
    .sort_values(ascending=False)
)

print("\n2. GDP Growth Volatility:")
print(growthVolatility)

print("\nHighest Volatility:")
print(growthVolatility.head(1))


# 3. Lowest GDP Growth in 2020
lowestGDP2020 = (
    cleanDF[cleanDF['date'] == 2020]
    .sort_values(by='value', ascending=True)
)

print("\n3. Lowest GDP Growth in 2020:")
print(
    lowestGDP2020[
        ['country_name', 'date', 'value']
    ].head(1).to_string(index=False)
)
