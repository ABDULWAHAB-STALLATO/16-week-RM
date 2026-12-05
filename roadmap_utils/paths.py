"""Resolve paths from the repository, independent of the working directory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def output_dir(day):
    path = ROOT / f"D{day}" / "outputs"
    path.mkdir(parents=True, exist_ok=True)
    return path
