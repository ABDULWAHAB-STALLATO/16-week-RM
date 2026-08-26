# Lahore Geo Report — Day 45 Packaging Project

> A reproducible geospatial pipeline that loads vector + raster data,
> reprojects, clips, and generates an overlay figure.

## Data Sources

| Dataset | Format | CRS | Notes |
|---------|--------|-----|-------|
| Synthetic elevation raster | GeoTIFF | EPSG:4326 | 200x200 random floats representing elevation |
| Synthetic district boundary | GeoPackage | EPSG:4326 | Single bounding-box polygon |

> **Note:** This demo uses synthetic data so the pipeline is fully
> self-contained. For real projects, replace `create_demo_data()` with
> actual file loading and document the source + license here.

## Steps Taken

1. Created synthetic raster (200x200, EPSG:4326) and vector boundary
2. Loaded boundary shapefile and raster into memory
3. Reprojected boundary to **EPSG:32643 (UTM 43N)** for accurate area calculations
4. Calculated district area in square kilometres
5. Clipped raster to district boundary using `rasterio.mask`
6. Generated overlay figure (elevation heatmap + boundary outline)
7. Verified output checksums for reproducibility

## Project Structure

```
geo_report_project/
├── data/               # raw inputs — never overwritten
├── src/
│   └── geo_pipeline.py # main reproducible pipeline
├── outputs/
│   ├── figures/        # generated PNGs
│   └── rasters/        # exported clipped GeoTIFFs
├── docs/
│   ├── README.md       # this file
│   └── processing_log.md
├── requirements.txt
└── .gitignore
```

## Reproducibility

Delete `outputs/` entirely and rerun:

```bash
cd geo_report_project
python src/geo_pipeline.py
```

The outputs will be regenerated identically (same MD5 hashes).

## Overlay Figure

![Lahore Elevation Overlay](../outputs/figures/lahore_overlay.png)

## How to Run

```bash
pip install -r requirements.txt
python src/geo_pipeline.py
```
