"""
generate_data.py
================
W9 D4 – Data Generator
Generates two files:
  1. data/pakistan_districts.geojson  — simplified district boundaries
  2. data/punjab_elevation.tif        — synthetic elevation raster (GeoTIFF)

Run this FIRST before running day44_overlay.py
"""

import json
import numpy as np
import rasterio
from rasterio.transform import from_bounds
from pathlib import Path

# ─── OUTPUT PATHS ─────────────────────────────────────────────────────────────
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

GEOJSON_PATH = DATA_DIR / "pakistan_districts.geojson"
RASTER_PATH  = DATA_DIR / "punjab_elevation.tif"


# ══════════════════════════════════════════════════════════════════════════════
# PART 1 — GENERATE GEOJSON (Pakistan Punjab Districts)
# Real approximate boundary coordinates for key districts
# ══════════════════════════════════════════════════════════════════════════════

def build_geojson():
    """
    Returns a GeoJSON FeatureCollection with simplified boundaries
    for 8 Punjab districts including Lahore.
    Coordinates are real approximate lat/lon (EPSG:4326).
    """

    # Each district is defined as a list of [lon, lat] polygon rings
    # These are simplified but geographically realistic boundaries
    districts = [

        {
            "district": "Lahore",
            "province": "Punjab",
            "coords": [
                # Outer ring of Lahore district (simplified, real approx)
                [73.85, 31.35],
                [74.00, 31.25],
                [74.20, 31.18],
                [74.45, 31.15],
                [74.65, 31.20],
                [74.75, 31.35],
                [74.70, 31.55],
                [74.58, 31.70],
                [74.40, 31.78],
                [74.20, 31.80],
                [74.00, 31.75],
                [73.88, 31.62],
                [73.82, 31.48],
                [73.85, 31.35],       # POLYGON RING MUST BE CLOSED (first point == last point)
            ]
        },

        {
            "district": "Sheikhupura",
            "province": "Punjab",
            "coords": [
                [73.60, 31.55],
                [73.75, 31.45],
                [73.85, 31.35],
                [73.82, 31.48],
                [73.88, 31.62],
                [74.00, 31.75],
                [73.90, 31.88],
                [73.75, 31.95],
                [73.55, 31.90],
                [73.45, 31.75],
                [73.50, 31.60],
                [73.60, 31.55],
            ]
        },

        {
            "district": "Gujranwala",
            "province": "Punjab",
            "coords": [
                [74.00, 31.75],
                [74.20, 31.80],
                [74.40, 31.78],
                [74.55, 31.90],
                [74.50, 32.10],
                [74.30, 32.25],
                [74.10, 32.20],
                [73.90, 32.10],
                [73.80, 31.98],
                [73.90, 31.88],
                [74.00, 31.75],
            ]
        },

        {
            "district": "Kasur",
            "province": "Punjab",
            "coords": [
                [74.20, 31.18],
                [74.45, 31.15],
                [74.65, 31.05],
                [74.85, 31.00],
                [74.90, 31.15],
                [74.80, 31.32],
                [74.75, 31.35],
                [74.65, 31.20],
                [74.45, 31.15],
                [74.20, 31.18],
            ]
        },

        {
            "district": "Nankana Sahib",
            "province": "Punjab",
            "coords": [
                [73.55, 31.28],
                [73.70, 31.18],
                [73.90, 31.15],
                [74.00, 31.25],
                [73.85, 31.35],
                [73.75, 31.45],
                [73.60, 31.55],
                [73.45, 31.45],
                [73.42, 31.30],
                [73.55, 31.28],
            ]
        },

        {
            "district": "Sialkot",
            "province": "Punjab",
            "coords": [
                [74.40, 31.78],
                [74.58, 31.70],
                [74.70, 31.55],
                [74.80, 31.60],
                [74.95, 31.75],
                [74.90, 31.95],
                [74.70, 32.10],
                [74.55, 31.90],
                [74.40, 31.78],
            ]
        },

        {
            "district": "Faisalabad",
            "province": "Punjab",
            "coords": [
                [72.80, 31.00],
                [73.10, 30.85],
                [73.40, 30.90],
                [73.60, 31.10],
                [73.55, 31.28],
                [73.42, 31.30],
                [73.20, 31.25],
                [72.95, 31.20],
                [72.80, 31.00],
            ]
        },

        {
            "district": "Hafizabad",
            "province": "Punjab",
            "coords": [
                [73.45, 31.75],
                [73.55, 31.90],
                [73.75, 31.95],
                [73.90, 31.88],
                [73.80, 31.98],
                [73.70, 32.05],
                [73.50, 32.00],
                [73.35, 31.90],
                [73.38, 31.78],
                [73.45, 31.75],
            ]
        },

    ]

    # Build GeoJSON FeatureCollection
    features = []

    for d in districts:
        ring = d["coords"]

        # Close the ring (first point == last point) if not already closed
        if ring[0] != ring[-1]:
            ring = ring + [ring[0]]

        feature = {
            "type": "Feature",
            "properties": {
                "district":  d["district"],
                "province":  d["province"],
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [ring]   # GeoJSON polygon = list of rings
            }
        }

        features.append(feature)

    geojson = {
        "type": "FeatureCollection",
        "crs": {
            "type": "name",
            "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}
        },
        "features": features
    }

    return geojson


# ══════════════════════════════════════════════════════════════════════════════
# PART 2 — GENERATE SYNTHETIC ELEVATION RASTER (GeoTIFF)
# Covers Punjab area with realistic-looking elevation data
# ══════════════════════════════════════════════════════════════════════════════

def build_raster():
    """
    Creates a synthetic single-band GeoTIFF covering Punjab, Pakistan.
    Elevation values are synthetic but spatially realistic:
      - Higher values toward NE (foothills of Himalayas)
      - Lower values toward SW (Indus plain)
    CRS: EPSG:4326 (WGS84, degrees)
    Resolution: ~1km per pixel (0.01 degree)
    """

    # Bounding box covering Punjab + surrounding area
    # west, south, east, north
    west  = 72.50
    south = 30.50
    east  = 75.50
    north = 32.50

    # Pixel size ~1km at this latitude
    pixel_size = 0.01   # degrees

    # Grid dimensions
    width  = int((east  - west)  / pixel_size)
    height = int((north - south) / pixel_size)

    print(f"  Raster grid: {width} cols × {height} rows")

    # ── Build elevation grid ─────────────────────────────────────────────────

    # Create coordinate grids
    lons = np.linspace(west,  east,  width)
    lats = np.linspace(north, south, height)   # north-to-south (top=north)

    lon_grid, lat_grid = np.meshgrid(lons, lats)

    np.random.seed(42)   # reproducible

    # Base elevation: increases toward NE (Himalayan foothills)
    # Pakistan plains: ~200-400m, foothills: 400-2000m
    base = (
        200                                       # minimum elevation (m)
        + 800  * ((lon_grid - west)  / (east - west))    # increases east
        + 1200 * ((lat_grid - south) / (north - south))  # increases north
    )

    # Add Indus River valley (lower elevation, runs SW)
    # Rough Indus path through this region
    indus_lon = 73.0 + 0.3 * (lat_grid - south) / (north - south)
    indus_mask = np.exp(-0.5 * ((lon_grid - indus_lon) / 0.3) ** 2)
    river_effect = -300 * indus_mask

    # Add random terrain noise (hills, ridges)
    noise = np.random.normal(0, 80, (height, width))

    # Smooth noise with a simple box filter
    from scipy.ndimage import uniform_filter
    noise = uniform_filter(noise, size=5)

    # Combine all components
    elevation = base + river_effect + noise

    # Clip to realistic range (150m to 3000m)
    elevation = np.clip(elevation, 150, 3000).astype(np.float32)

    return elevation, west, south, east, north, width, height


# ══════════════════════════════════════════════════════════════════════════════
# MAIN — Save both files
# ══════════════════════════════════════════════════════════════════════════════

def main():

    print("=" * 60)
    print("  W9 D4 — Data Generator")
    print("=" * 60)

    # ── Save GeoJSON ──────────────────────────────────────────────────────────
    print("\n[1/2] Generating Pakistan districts GeoJSON ...")
    geojson = build_geojson()

    with open(GEOJSON_PATH, "w") as f:
        json.dump(geojson, f, indent=2)

    district_count = len(geojson["features"])
    print(f"  Saved {district_count} districts → {GEOJSON_PATH}")

    # ── Save GeoTIFF ──────────────────────────────────────────────────────────
    print("\n[2/2] Generating synthetic elevation GeoTIFF ...")
    elevation, west, south, east, north, width, height = build_raster()

    # Affine transform: maps pixel indices to geographic coordinates
    # from_bounds(west, south, east, north, width, height)
    transform = from_bounds(west, south, east, north, width, height)

    raster_meta = {
        "driver":    "GTiff",
        "dtype":     "float32",
        "width":     width,
        "height":    height,
        "count":     1,           # single band (elevation)
        "crs":       "EPSG:4326", # WGS84
        "transform": transform,
        "nodata":    -9999.0,
    }

    with rasterio.open(RASTER_PATH, "w", **raster_meta) as dst:
        dst.write(elevation, 1)   # band index starts at 1

    print(f"  Saved elevation raster → {RASTER_PATH}")
    print(f"  Shape   : {height} rows × {width} cols")
    print(f"  Bounds  : W={west} S={south} E={east} N={north}")
    print(f"  Min elev: {elevation.min():.1f} m")
    print(f"  Max elev: {elevation.max():.1f} m")
    print(f"  Mean elev: {elevation.mean():.1f} m")

    print("\n" + "=" * 60)
    print("  ✅ Data generation complete!")
    print("  Now run:  python day44_overlay.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
