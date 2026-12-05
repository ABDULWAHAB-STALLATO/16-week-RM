"""Small georeferenced educational simulation, not satellite observations."""
from pathlib import Path
import numpy as np
import pandas as pd
import rasterio
from rasterio.transform import from_origin
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from .paths import ROOT, output_dir

CLASSES = {1: "Water", 2: "Vegetation", 3: "Urban", 4: "Bare soil"}
COLORS = ["#2389da", "#229954", "#b03a2e", "#d4ac0d"]


def create_raster():
    """Make four spectral bands with idealized class signatures and nodata."""
    folder = ROOT / "D70/data"
    folder.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    height, width = 64, 64
    rr, cc = np.indices((height, width))
    # Each vertical class stripe crosses northern training/southern validation regions.
    labels = (cc // 16 + 1).astype("uint8")
    signatures = np.array([[.12, .10, .04, .02], [.05, .13, .06, .55],
                           [.20, .22, .25, .28], [.25, .29, .35, .39]])
    pixels = signatures[labels-1] + rng.normal(0, .035, (height, width, 4))
    pixels = np.clip(pixels, 0, 1).astype("float32")
    pixels[:3, :3, :] = -9999
    labels[:3, :3] = 0
    profile = {"driver": "GTiff", "height": height, "width": width,
               "count": 4, "dtype": "float32", "crs": "EPSG:32643",
               "transform": from_origin(430000, 3500000, 30, 30), "nodata": -9999}
    path = folder / "synthetic_multiband.tif"
    with rasterio.open(path, "w", **profile) as dst:
        dst.write(np.moveaxis(pixels, -1, 0))
        for i, name in enumerate(["Blue", "Green", "Red", "Near infrared"], 1):
            dst.set_band_description(i, name)
        dst.update_tags(source="Educational synthetic simulation; no sensor or acquisition date")
    label_path = folder / "synthetic_labels.tif"
    with rasterio.open(label_path, "w", **{**profile, "count": 1, "dtype": "uint8", "nodata": 0}) as dst:
        dst.write(labels, 1)
    return path, label_path


def classify_raster(path, label_path):
    with rasterio.open(path) as src, rasterio.open(label_path) as lab:
        if (src.shape != lab.shape or src.crs != lab.crs or src.transform != lab.transform):
            raise ValueError("Imagery and labels must share grid, transform and CRS.")
        bands = src.read(masked=True)
        labels = lab.read(1)
        profile = src.profile.copy()
        metadata = {"crs": str(src.crs), "shape": list(src.shape), "bands": src.count,
                    "nodata": src.nodata, "transform": list(src.transform),
                    "source": "Educational synthetic simulation"}
    x = np.moveaxis(bands.filled(np.nan), 0, -1).reshape(-1, bands.shape[0])
    y = labels.ravel()
    valid = np.isfinite(x).all(axis=1) & np.isin(y, list(CLASSES))
    rows = np.repeat(np.arange(labels.shape[0]), labels.shape[1])
    # 8-row buffer reduces adjacency leakage. No random pixel split.
    train = valid & (rows < 28)
    validation = valid & (rows >= 36)
    if not train.any() or not validation.any() or len(np.unique(y[train])) < 4:
        raise ValueError("Spatial regions need valid samples of all four classes.")
    model = RandomForestClassifier(n_estimators=80, max_depth=8, random_state=42, n_jobs=1)
    model.fit(x[train], y[train])
    pred = model.predict(x[validation])
    classified = np.zeros(y.shape, dtype="uint8")
    classified[valid] = model.predict(x[valid])
    classified = classified.reshape(labels.shape)
    out = output_dir(70)
    profile.update(count=1, dtype="uint8", nodata=0, compress="lzw")
    with rasterio.open(out / "classified_landcover.tif", "w", **profile) as dst:
        dst.write(classified, 1)
        dst.update_tags(source="Synthetic educational classification", classes=str(CLASSES))
    report = classification_report(y[validation], pred, labels=list(CLASSES),
                                   target_names=list(CLASSES.values()), output_dict=True, zero_division=0)
    pd.DataFrame(report).T.to_csv(out / "classification_report.csv")
    return {"map": classified, "labels": labels, "metadata": metadata, "model": model,
            "accuracy": float(accuracy_score(y[validation], pred)),
            "confusion": confusion_matrix(y[validation], pred, labels=list(CLASSES)),
            "train_pixels": int(train.sum()), "validation_pixels": int(validation.sum()),
            "report": report}
