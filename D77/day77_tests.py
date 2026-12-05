"""Day 77 - Meaningful offline tests for the implemented capstone.

Overview: verify behavior at data, API and prediction boundaries.
Preparation: tiny in-memory frames and deterministic house data; no live network.
Implementation: pytest fixtures, parametrized cases and mocked HTTP responses.
Verification: run pytest or the explicit --dry-run functional demonstration.
Visualization: run the capstone notebook for finance/model plots; tests assert
their underlying calculations instead of comparing fragile image bytes.
Practice 1: add a duplicate-date ordering case. Practice 2: test a NASA video entry.
Summary: test externally meaningful behavior, including failures, not internal steps.
"""
import argparse
import json
from pathlib import Path
import sys
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import numpy as np
import pandas as pd
import pytest
import requests
from roadmap_utils.finance import clean_prices, price_features, load_prices
from roadmap_utils.ml import train_house, predict_house, validate_house, save_house, load_or_train_house
from roadmap_utils.nasa import get_apod, validate_date


def prices():
    return pd.DataFrame({"Date": ["2024-01-01", "2024-01-02", "2024-01-03"], "Close": [100, 110, 99]})


@pytest.fixture(scope="module")
def bundle():
    return train_house()


def test_returns_drawdown_and_moving_average():
    result = price_features(prices(), window=2)
    assert np.isnan(result.daily_return.iloc[0])
    np.testing.assert_allclose(result.daily_return.iloc[1:], [.1, -.1])
    np.testing.assert_allclose(result.drawdown, [0, 0, -.1])
    np.testing.assert_allclose(result.moving_average.iloc[1:], [105, 104.5])
    assert np.isnan(result.rolling_volatility.iloc[1])
    assert result.rolling_volatility.iloc[2] == pytest.approx(np.std([.1, -.1], ddof=1)*np.sqrt(252))


def test_cleaning_and_duplicate_dates():
    frame = pd.DataFrame({"Date": ["2024-01-02", "bad", "2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"],
                          "Close": [110, 4, "100", 120, np.nan, np.inf]})
    cleaned = clean_prices(frame)
    assert cleaned.Close.tolist() == [100, 120]
    assert cleaned.Date.is_monotonic_increasing
    assert len(frame) == 6  # caller's data is not mutated


@pytest.mark.parametrize("frame", [pd.DataFrame(), pd.DataFrame({"Date": ["2024-01-01"]}),
    pd.DataFrame({"Date": ["bad", "2024-01-01"], "Close": [20, -1]}),
    pd.DataFrame({"Date": ["2024-01-01"], "Close": [100]})])
def test_invalid_price_data(frame):
    with pytest.raises(ValueError):
        clean_prices(frame)


@pytest.mark.parametrize("window", [0, 1, -1, 2.5, True, "20"])
def test_invalid_windows(window):
    with pytest.raises(ValueError):
        price_features(prices(), window)


def test_bundled_dataset_available():
    frame = load_prices()
    assert len(frame) > 100 and frame.Date.is_monotonic_increasing


def test_prediction_shape_and_feature_order(bundle):
    frame = pd.DataFrame([{"age_years": 10, "bedrooms": 3, "area_m2": 120}]*2)
    prediction = predict_house(bundle, frame)
    assert prediction.shape == (2,) and np.isfinite(prediction).all()
    np.testing.assert_allclose(prediction, predict_house(bundle, frame[list(reversed(frame.columns))]))


@pytest.mark.parametrize("values", [
    {"area_m2": 0, "bedrooms": 3, "age_years": 10},
    {"area_m2": 120, "bedrooms": 2.5, "age_years": 10},
    {"area_m2": 120, "bedrooms": 3, "age_years": np.nan},
    {"area_m2": np.inf, "bedrooms": 3, "age_years": 10},
    {"area_m2": 120, "bedrooms": 3, "age_years": -1},
    {"area_m2": "bad", "bedrooms": 3, "age_years": 10},
    {"area_m2": 120, "bedrooms": 3},
    {"area_m2": 120, "bedrooms": 3, "age_years": 10, "extra": 1}])
def test_invalid_model_inputs(values):
    with pytest.raises(ValueError):
        validate_house(pd.DataFrame([values]))


def test_empty_model_input():
    with pytest.raises(ValueError):
        validate_house(pd.DataFrame(columns=["area_m2", "bedrooms", "age_years"]))


def test_duplicate_feature_names_are_rejected():
    with pytest.raises(ValueError):
        validate_house(pd.DataFrame([[120, 120, 3, 10]], columns=["area_m2", "area_m2", "bedrooms", "age_years"]))


def test_duplicate_price_columns_are_rejected():
    with pytest.raises(ValueError):
        clean_prices(pd.DataFrame([["2024-01-01", 100, 100]], columns=["Date", "Close", "Close"]))


def test_saved_model_roundtrip(tmp_path, bundle):
    path = tmp_path / "house.joblib"
    original = save_house(path)
    loaded = load_or_train_house(path)
    frame = pd.DataFrame([{"area_m2": 120, "bedrooms": 3, "age_years": 10}])
    np.testing.assert_allclose(predict_house(original, frame), predict_house(loaded, frame))
    assert path.with_suffix(".json").exists()


@pytest.mark.parametrize("value", ["bad", "1990-01-01", "2999-01-01", "2024-02-30", None])
def test_invalid_apod_dates(value):
    with pytest.raises(ValueError):
        validate_date(value)


def test_offline_mode_never_calls_network():
    client = Mock()
    payload = get_apod("2024-01-01", offline=True, session=client)
    assert payload["offline"] and "synthetic" in payload["source"]
    client.get.assert_not_called()


@pytest.mark.parametrize("error", [requests.Timeout("secret-must-not-leak"),
    requests.ConnectionError("secret-must-not-leak"), requests.HTTPError("secret-must-not-leak")])
def test_api_error_fallback_is_redacted(error):
    client = Mock(); client.get.side_effect = error
    result = get_apod("2024-01-01", api_key="secret-must-not-leak", offline=False, session=client)
    assert result["offline"] and "secret-must-not-leak" not in json.dumps(result)
    assert client.get.call_args.kwargs["timeout"] == (3.05, 12)


@pytest.mark.parametrize("status", [401, 429, 500])
def test_http_error_statuses(status):
    response = Mock(status_code=status)
    response.raise_for_status.side_effect = requests.HTTPError("redacted")
    client = Mock(); client.get.return_value = response
    assert get_apod("2024-01-01", api_key="test", offline=False, session=client)["offline"]


@pytest.mark.parametrize("payload", [[], {}, {"title": "Example"},
    {"title": "Example", "explanation": "x", "date": "2024-01-01", "media_type": "image", "url": "javascript:alert(1)"}])
def test_bad_api_payload(payload):
    response = Mock(); response.json.return_value = payload
    client = Mock(); client.get.return_value = response
    assert get_apod("2024-01-01", api_key="test", offline=False, session=client)["offline"]


def test_valid_api_response():
    data = {"title": "Example", "explanation": "Mock only", "date": "2024-01-01",
            "media_type": "image", "url": "https://example.com/image.jpg"}
    response = Mock(); response.json.return_value = data
    client = Mock(); client.get.return_value = response
    result = get_apod("2024-01-01", api_key="test", offline=False, session=client)
    assert not result["offline"] and result["source"] == "NASA APOD API"


def test_invalid_json_falls_back():
    response = Mock(); response.json.side_effect = ValueError("invalid JSON")
    client = Mock(); client.get.return_value = response
    assert get_apod("2024-01-01", api_key="test", offline=False, session=client)["offline"]


def test_video_api_response():
    response = Mock()
    response.json.return_value = {"title": "Mock video", "explanation": "Test only", "date": "2024-01-01",
                                  "media_type": "video", "url": "https://example.com/video"}
    client = Mock(); client.get.return_value = response
    result = get_apod("2024-01-01", api_key="test", offline=False, session=client)
    assert not result["offline"] and result["media_type"] == "video"


def test_missing_key_is_offline():
    client = Mock()
    assert get_apod("2024-01-01", api_key="", offline=False, session=client)["offline"]
    client.get.assert_not_called()


def test_eo_export_preserves_grid():
    from roadmap_utils.eo import create_raster, classify_raster
    import rasterio
    path, labels = create_raster()
    result = classify_raster(path, labels)
    with rasterio.open(path) as source, rasterio.open(ROOT / "D70/outputs/classified_landcover.tif") as output:
        assert output.crs == source.crs and output.transform == source.transform
        assert output.count == 1 and output.nodata == 0 and output.shape == source.shape
    assert set(np.unique(result["map"])) == {0, 1, 2, 3, 4}
    assert result["train_pixels"] > 0 and result["validation_pixels"] > 0


def dry_run():
    """Small end-to-end check; includes an expected, handled error demonstration."""
    bundle = train_house()
    frame = pd.DataFrame([{"area_m2": 120, "bedrooms": 3, "age_years": 10}])
    result = {"offline_nasa": get_apod("2024-01-01")["offline"],
              "finance_rows": len(price_features(load_prices())),
              "prediction_shape": list(predict_house(bundle, frame).shape),
              "model_metrics": bundle["metrics"]}
    try:
        clean_prices(pd.DataFrame())
    except ValueError as exc:
        result["expected_handled_error"] = str(exc)
    folder = ROOT / "D77/outputs"; folder.mkdir(parents=True, exist_ok=True)
    (folder / "dry_run.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    if parser.parse_args().dry_run:
        dry_run()
    else:
        raise SystemExit(pytest.main([__file__, "-v", f"--junitxml={ROOT / 'roadmap_reports/pytest.xml'}"]))
