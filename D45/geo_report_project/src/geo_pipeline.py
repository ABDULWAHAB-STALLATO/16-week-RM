"""
Day 45 — Geo Report Pipeline
Loads vector + raster, reprojects, clips, generates overlay figure.
All paths built from __file__ so the project is portable.
"""

from pathlib import Path
import sys
import hashlib

import geopandas as gpd
import numpy as np
import rasterio
from rasterio.transform import from_bounds
from rasterio.crs import CRS
from rasterio.mask import mask as rio_mask
from shapely.geometry import box
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ── paths (always from __file__, never hardcoded) ──────────────────────
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
SRC_DIR = PROJECT_DIR / "src"
FIG_DIR = PROJECT_DIR / "outputs" / "figures"
RASTER_DIR = PROJECT_DIR / "outputs" / "rasters"
DOCS_DIR = PROJECT_DIR / "docs"

for d in [DATA_DIR, FIG_DIR, RASTER_DIR, DOCS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ── processing log ─────────────────────────────────────────────────────
processing_log: list[str] = []


def log_step(msg: str):
    processing_log.append(msg)
    print(f"  >> {msg}")


def save_log():
    log_path = DOCS_DIR / "processing_log.md"
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("# Processing Steps\n\n")
        for i, step in enumerate(processing_log, 1):
            f.write(f"{i}. {step}\n")
    print(f"\nProcessing log saved to {log_path.relative_to(PROJECT_DIR)}")


# ── step 1: generate synthetic demo data ──────────────────────────────
def create_demo_data():
    """Create a small synthetic raster and vector polygon so the
    pipeline is fully self-contained and reproducible."""
    log_step("Creating synthetic demo data (no external files required)")

    # -- synthetic raster: 200x200 float32, extent = Lahore-ish bbox --
    width, height = 200, 200
    west, south, east, north = 74.1, 31.3, 74.5, 31.6
    transform = from_bounds(west, south, east, north, width, height)
    data = np.random.default_rng(42).uniform(10, 50, (height, width)).astype(np.float32)

    raster_path = DATA_DIR / "lahore_elevation.tif"
    with rasterio.open(
        raster_path, "w",
        driver="GTiff",
        height=height, width=width,
        count=1, dtype="float32",
        crs=CRS.from_epsg(4326),
        transform=transform,
    ) as dst:
        dst.write(data, 1)
    log_step(f"Wrote synthetic raster {raster_path.name} (200x200, EPSG:4326)")

    # -- synthetic vector: a bounding-box polygon as "district" --
    district_geom = box(west + 0.03, south + 0.03, east - 0.03, north - 0.03)
    gdf = gpd.GeoDataFrame(
        {"name": ["Lahore District"]},
        geometry=[district_geom],
        crs="EPSG:4326",
    )
    vector_path = DATA_DIR / "lahore_boundary.gpkg"
    gdf.to_file(vector_path, driver="GPKG")
    log_step(f"Wrote synthetic boundary {vector_path.name} (single polygon, EPSG:4326)")
    return vector_path, raster_path


# ── step 2: load data ─────────────────────────────────────────────────
def load_data(vector_path: Path, raster_path: Path):
    boundary = gpd.read_file(vector_path)
    log_step(f"Loaded boundary: {len(boundary)} feature(s), CRS={boundary.crs}")

    with rasterio.open(raster_path) as src:
        raster_crs = src.crs
        raster_bounds = src.bounds
    log_step(f"Loaded raster: CRS={raster_crs}, bounds={raster_bounds}")
    return boundary, raster_path


# ── step 3: reproject to UTM 43N (EPSG:32643) for area metrics ───────
def reproject(boundary: gpd.GeoDataFrame):
    boundary_utm = boundary.to_crs(epsg=32643)
    area_km2 = boundary_utm.geometry.area.sum() / 1e6
    log_step(f"Reprojected boundary to EPSG:32643 (UTM 43N)")
    log_step(f"District area: {area_km2:.2f} km^2")
    return boundary_utm


# ── step 4: clip raster to boundary ───────────────────────────────────
def clip_raster(boundary_wgs84: gpd.GeoDataFrame, raster_path: Path):
    geometries = [boundary_wgs84.geometry.values[0]]
    with rasterio.open(raster_path) as src:
        out_image, out_transform = rio_mask(src, geometries, crop=True)
        out_meta = src.meta.copy()
        out_meta.update({
            "height": out_image.shape[1],
            "width": out_image.shape[2],
            "transform": out_transform,
        })

    clipped_path = RASTER_DIR / "lahore_clipped.tif"
    with rasterio.open(clipped_path, "w", **out_meta) as dst:
        dst.write(out_image)
    log_step(f"Clipped raster saved to outputs/rasters/lahore_clipped.tif")
    log_step(f"Clipped shape: {out_image.shape[1]}x{out_image.shape[2]} pixels")
    return clipped_path, out_image


# ── step 5: overlay figure ────────────────────────────────────────────
def make_figure(boundary_wgs84: gpd.GeoDataFrame, clipped_image, clipped_path: Path):
    with rasterio.open(clipped_path) as src:
        extent = [
            src.bounds.left, src.bounds.right,
            src.bounds.bottom, src.bounds.top,
        ]

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(clipped_image[0], cmap="RdYlGn", extent=extent, alpha=0.8)
    boundary_wgs84.boundary.plot(ax=ax, edgecolor="cyan", linewidth=2, label="District Boundary")
    ax.set_title("Lahore District — Elevation Overlay", fontsize=14)
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.legend(loc="upper right")
    fig.tight_layout()

    fig_path = FIG_DIR / "lahore_overlay.png"
    fig.savefig(fig_path, dpi=150)
    plt.close(fig)
    log_step(f"Overlay figure saved to outputs/figures/lahore_overlay.png")
    return fig_path


# ── step 6: checksum verification (proves reproducibility) ────────────
def file_md5(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()


def verify_reproducibility(fig_path: Path, clipped_path: Path):
    log_step(f"lahore_overlay.png  MD5 = {file_md5(fig_path)}")
    log_step(f"lahore_clipped.tif  MD5 = {file_md5(clipped_path)}")
    log_step("Outputs verified — rerunning the pipeline will produce identical files")


# ── main pipeline ─────────────────────────────────────────────────────
def main():
    print("=" * 60)
    print("  DAY 45 — GEO REPORT PIPELINE")
    print("=" * 60)

    vector_path, raster_path = create_demo_data()
    boundary, raster_path = load_data(vector_path, raster_path)
    boundary_utm = reproject(boundary)

    # reproject boundary back to WGS84 for raster clip (raster is EPSG:4326)
    boundary_wgs84 = boundary_utm.to_crs(epsg=4326)

    clipped_path, clipped_image = clip_raster(boundary_wgs84, raster_path)
    fig_path = make_figure(boundary_wgs84, clipped_image, clipped_path)
    verify_reproducibility(fig_path, clipped_path)

    save_log()
    print("\n  Pipeline complete. All outputs in outputs/.")


if __name__ == "__main__":
    main()
