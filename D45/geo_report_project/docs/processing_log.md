# Processing Steps

1. Creating synthetic demo data (no external files required)
2. Wrote synthetic raster lahore_elevation.tif (200x200, EPSG:4326)
3. Wrote synthetic boundary lahore_boundary.gpkg (single polygon, EPSG:4326)
4. Loaded boundary: 1 feature(s), CRS=EPSG:4326
5. Loaded raster: CRS=EPSG:4326, bounds=BoundingBox(left=74.1, bottom=31.3, right=74.5, top=31.6)
6. Reprojected boundary to EPSG:32643 (UTM 43N)
7. District area: 859.40 km^2
8. Clipped raster saved to outputs/rasters/lahore_clipped.tif
9. Clipped shape: 161x170 pixels
10. Overlay figure saved to outputs/figures/lahore_overlay.png
11. lahore_overlay.png  MD5 = 0dcd3ca1e1e71a1617c50d07a3d7c3c2
12. lahore_clipped.tif  MD5 = 5018d80223a313ddb1e77d7613f6686c
13. Outputs verified — rerunning the pipeline will produce identical files
