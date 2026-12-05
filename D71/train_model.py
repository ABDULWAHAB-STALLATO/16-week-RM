"""Create a trusted local artifact: python D71/train_model.py"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from roadmap_utils.ml import save_house

if __name__ == "__main__":
    bundle = save_house(ROOT / "D71/outputs/models/house_pipeline.joblib")
    print(bundle["metrics"])
