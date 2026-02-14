import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("world_population.csv", skiprows=4, engine="python")

print(df.head())
print(df.columns)

year = "2022"  #year choosed randomly

population = df[["Country Name", year]].dropna()
population = population.sort_values(by=year, ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.bar(population["Country Name"], population[year])
plt.xticks(rotation=45)
plt.title("Top 10 Countries by Population (2022)")
plt.xlabel("Country")
plt.ylabel("Population")
plt.tight_layout()
plt.show()
