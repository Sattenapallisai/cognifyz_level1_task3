import pandas as pd
import folium

df = pd.read_csv("Dataset.csv")

# Create map centered around average location
m = folium.Map(
    location=[df['Latitude'].mean(), df['Longitude'].mean()],
    zoom_start=5
)

# Add restaurant markers
for index, row in df.head(500).iterrows():  # limit for speed
    folium.Marker(
        [row['Latitude'], row['Longitude']]
    ).add_to(m)

# Save map
m.save("restaurant_map.html")

print("Map saved successfully!")