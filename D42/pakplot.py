import geopandas as gpd
from shapely.geometry import Point
import matplotlib.pyplot as plt
import pandas as pd

world = gpd.read_file("world copy.geojson")
pak=world[world["name"] == "Pakistan"]
pak_dist=gpd.read_file("pakistan_districts copy.geojson")
pak_cities=gpd.read_file("citydatapak.geojson")

print(world.head())
print(pak.head())
print(pak_dist.head())
print(pak_cities.head())

fig, ax = plt.subplots(figsize=(10, 12))
pak.plot(ax=ax,alpha=0.3,color="lightblue",edgecolor="red",linewidth=3)
pak_dist.plot(ax=ax,color="lightyellow",edgecolor="gray",linewidth=1)
for idx, row in pak_dist.iterrows():
    ax.annotate(row["district"],xy=(row.geometry.centroid.x, row.geometry.centroid.y),xytext=(4, 4),textcoords="offset points",fontsize=8)
pak_cities.plot(ax=ax,color="red",markersize=2)
# for idx, row in pak_cities.iterrows():
#     ax.annotate(
#         row["name"],xy=(row.geometry.x, row.geometry.y),xytext=(4, 4),textcoords="offset points",fontsize=4
#     )
plt.tight_layout()
plt.savefig("pakistan_map.png", dpi=200, bbox_inches="tight")
plt.show()  