import geopandas as gpd
from shapely.geometry import Point
import matplotlib.pyplot as plt
import pandas as pd

world = gpd.read_file("world.geojson")

print(world.head())
print(world.shape)
print(world.columns.tolist())
print(world.crs)
world.info()

# geometry = world[world["name"] == "Pakistan"].geometry.values[0]
# print(geometry)

def plot_country_borders(country_name, figsize=(12, 10)):
    country_data = world[world["name"] == country_name]
    if country_data.empty:
        print(f"Country '{country_name}' not found!")
        return None, None
    
    country_geom = country_data.geometry.values[0]
    
    fig, ax = plt.subplots(figsize=figsize)
    gpd.GeoSeries([country_geom]).plot(ax=ax,alpha=0.3,color="lightblue",edgecolor="red",linewidth=3)
    ax.set_title(f"{country_name} - Borders", fontsize=14, fontweight="bold")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.grid(True, alpha=0.3)
    return fig, ax


def plot_all_borders(figsize=(16, 12)):
    fig, ax = plt.subplots(figsize=figsize)
    world.plot(ax=ax,alpha=0.2,color="lightblue",edgecolor="red",linewidth=0.5)
    # for idx, row in world.iterrows():
    #     gpd.GeoSeries([row.geometry.boundary]).plot(ax=ax,color="darkblue",linewidth=0.5,alpha=0.7)
    
    ax.set_title("World - All Country Borders", fontsize=16, fontweight="bold")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.grid(True, alpha=0.3)
    return fig, ax

fig, ax = plot_country_borders("Pakistan")
plt.tight_layout()
plt.savefig("pakistan_borders.png", dpi=200, bbox_inches="tight")
plt.show()

# Plot all world borders (uncomment to run)
fig, ax = plot_all_borders()
plt.tight_layout()
plt.savefig("world_borders.png", dpi=200, bbox_inches="tight")
plt.show()