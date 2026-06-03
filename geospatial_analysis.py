import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Dataset.csv")

print(df.head())
print(df.columns)
plt.figure(figsize=(10,6))

plt.scatter(
    df['Longitude'],
    df['Latitude'],
    alpha=0.5
)

plt.title("Restaurant Locations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()
city_counts = df['City'].value_counts().head(10)

plt.figure(figsize=(10,5))
city_counts.plot(kind='bar')

plt.title("Top 10 Cities by Restaurant Count")
plt.xlabel("City")
plt.ylabel("Restaurants")
plt.show()
corr = df[['Latitude','Longitude','Aggregate rating']].corr()

print(corr)
plt.figure(figsize=(6,4))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Matrix")
plt.show()
