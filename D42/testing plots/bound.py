import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from shapely.geometry import Point

# --- Load district boundaries ---
districts = gpd.read_file("pakistan_districts.geojson")

# --- Make sure CRS is WGS84 ---
if districts.crs is None:
    districts = districts.set_crs("EPSG:4326")
else:
    districts = districts.to_crs("EPSG:4326")

# --- Create city points ---
city_data = pd.DataFrame({
    "city": ["Lahore", "Karachi", "Islamabad", "Peshawar",
             "Quetta", "Multan", "Faisalabad"],
    "lon":  [74.3587, 67.0011, 73.0479, 71.5249,
             66.9750, 71.4687, 73.0901],
    "lat":  [31.5204, 24.8607, 33.6844, 34.0151,
             30.1798, 30.1956, 31.4181]
})

geometry = [Point(lon, lat) for lon, lat in zip(city_data["lon"], city_data["lat"])]
cities = gpd.GeoDataFrame(city_data, geometry=geometry, crs="EPSG:4326")

# --- Plot ---
fig, ax = plt.subplots(figsize=(9, 12))

# District layer
districts.plot(
    ax=ax,
    color="lightyellow",
    edgecolor="gray",
    linewidth=0.4
)

# City points layer
cities.plot(
    ax=ax,
    color="red",
    markersize=60,
    zorder=5
)

# City labels
for _, row in cities.iterrows():
    ax.annotate(
        row["city"],
        xy=(row.geometry.x, row.geometry.y),
        xytext=(4, 4),
        textcoords="offset points",
        fontsize=8
    )

ax.set_title("Pakistan Districts + Major Cities", fontsize=14)
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

plt.tight_layout()
plt.savefig("pakistan_map.png", dpi=200, bbox_inches="tight")
plt.show()

# import geopandas as gpd
# from shapely.geometry import Point
# import pandas as pd
# import matplotlib.pyplot as plt


# districts_gdf = gpd.read_file("pakistan_districts.geojson")
# cities = pd.DataFrame({
#     "city": ["Lahore", "Karachi", "Islamabad", "Peshawar", "Quetta"],
#     "lon":  [74.3587,  67.0011,   73.0479,     71.5249,    66.9750],
#     "lat":  [31.5204,  24.8607,   33.6844,     34.0151,    3.1798]
# })

# geometry = [Point(lon, lat) for lon, lat in zip(cities["lon"], cities["lat"])]
# cities_gdf = gpd.GeoDataFrame(cities, geometry=geometry, crs="EPSG:4326")

# print(geometry)
# print(cities_gdf)
# print(cities_gdf.crs)
# fig, ax = plt.subplots(figsize=(8, 10))

# # Layer 1 — district polygons
# districts_gdf.plot(ax=ax, color="yellow", edgecolor="gray", linewidth=1)

# # Layer 2 — city points on top
# cities_gdf.plot(ax=ax, color="red", markersize=10, zorder=5)

# plt.title("Pakistan Districts + Major Cities")
# plt.show()


# # print(gdf.head())
# # print(gdf.shape)
# # print(gdf.columns)
# # print(gdf.dtypes)
# # print(gdf.crs)
# # gdf.info()

# # fig, ax = plt.subplots(figsize=(8, 10))
# # gdf.plot(ax=ax)
# # plt.title("Pakistan Districts")
# # plt.show()