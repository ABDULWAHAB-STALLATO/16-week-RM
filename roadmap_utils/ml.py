"""Train and persist an entire house-price pipeline with a feature contract."""
import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split, KFold, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
from .data import house_data

FEATURES = ["area_m2", "bedrooms", "age_years"]


def validate_house(frame):
    if frame.empty or not frame.columns.is_unique or set(frame.columns) != set(FEATURES):
        raise ValueError(f"Provide rows with exactly these features: {FEATURES}")
    x = frame.loc[:, FEATURES].apply(pd.to_numeric, errors="coerce")
    if not np.isfinite(x.to_numpy()).all():
        raise ValueError("All inputs must be finite numbers.")
    if not (x.area_m2.between(40, 240).all() and x.bedrooms.between(1, 5).all()
            and (x.bedrooms % 1 == 0).all() and x.age_years.between(0, 60).all()):
        raise ValueError("Use area 40-240 m2, integer bedrooms 1-5, age 0-60 years.")
    return x


def train_house():
    x, y = house_data()
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=.2, random_state=42)
    candidates = {"Linear regression": LinearRegression(),
                  "Random forest": RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42, n_jobs=1)}
    rows, fitted = [], {}
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    for name, estimator in candidates.items():
        model = make_pipeline(SimpleImputer(strategy="median"), estimator)
        scores = cross_val_score(model, x_train, y_train, cv=cv, scoring="neg_root_mean_squared_error")
        rows.append({"model": name, "cv_rmse": float(-scores.mean()), "cv_rmse_std": float(scores.std())})
        fitted[name] = model
    # Select using training folds only, then evaluate the chosen model once.
    comparison = pd.DataFrame(rows).sort_values("cv_rmse").reset_index(drop=True)
    winner = comparison.iloc[0]["model"]
    model = fitted[winner].fit(x_train, y_train)
    prediction = model.predict(x_test)
    metrics = {"selected_model": winner, "test_rmse": float(np.sqrt(mean_squared_error(y_test, prediction))),
               "test_r2": float(r2_score(y_test, prediction)), "train_rows": len(x_train), "test_rows": len(x_test),
               "data": "synthetic house prices; arbitrary currency units", "random_state": 42}
    return {"pipeline": model, "features": FEATURES, "metrics": metrics,
            "comparison": comparison, "x_test": x_test, "y_test": y_test, "prediction": prediction}


def predict_house(bundle, frame):
    if bundle.get("features") != FEATURES:
        raise ValueError("Model feature contract does not match this application.")
    return bundle["pipeline"].predict(validate_house(frame))


def save_house(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    bundle = train_house()
    joblib.dump(bundle, path)
    path.with_suffix(".json").write_text(json.dumps(bundle["metrics"], indent=2), encoding="utf-8")
    return bundle


def load_or_train_house(path):
    """Load only a trusted locally generated artifact, never an uploaded pickle."""
    path = Path(path)
    return joblib.load(path) if path.exists() else save_house(path)
