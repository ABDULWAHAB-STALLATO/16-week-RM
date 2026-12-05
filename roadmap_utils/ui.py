"""Streamlit presentation helpers kept separate from data/model functions."""
import os
from datetime import date
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from .finance import load_prices, clean_prices, price_features
from .ml import load_or_train_house, predict_house
from .nasa import get_apod
from .paths import ROOT


def nasa_key():
    """Secrets are never displayed, logged, or included in a cache signature."""
    try:
        return st.secrets.get("NASA_API_KEY", "") or os.environ.get("NASA_API_KEY", "")
    except (FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
        return os.environ.get("NASA_API_KEY", "")


@st.cache_data(ttl=3600, show_spinner=False)
def cached_apod(selected, offline=True, _api_key=""):
    # Underscore omits the secret from cache hashing; returned metadata contains no key.
    return get_apod(selected, api_key=_api_key, offline=offline)


@st.cache_data(ttl=600, show_spinner=False)
def cached_prices():
    return load_prices()


@st.cache_resource(show_spinner="Loading reproducible model...")
def cached_house():
    return load_or_train_house(ROOT / "D71/outputs/models/house_pipeline.joblib")


def starfield():
    rng = np.random.default_rng(42)
    fig, ax = plt.subplots(figsize=(9, 4), facecolor="#071426")
    ax.set_facecolor("#071426")
    ax.scatter(rng.uniform(0, 1, 250), rng.uniform(0, 1, 250), s=rng.uniform(1, 12, 250),
               color="#d6eaf8", alpha=.8)
    ax.set_title("Synthetic offline star field - not a NASA photograph", color="white")
    ax.axis("off")
    return fig


def nasa_view():
    st.subheader("NASA Space Explorer")
    offline = st.checkbox("Offline demonstration", value=True, key="nasa_offline")
    selected = st.date_input("APOD date", value=date(2024, 1, 1), min_value=date(1995, 6, 16), max_value=date.today())
    payload = cached_apod(selected.isoformat(), offline, _api_key=nasa_key())
    st.caption(f"Source: {payload['source']} | {payload['status']}")
    st.markdown(f"**{payload['title']}**")
    if payload["offline"]:
        fig = starfield(); st.pyplot(fig); plt.close(fig)
    elif payload["media_type"] == "image":
        st.image(payload["url"], caption=f"APOD {payload['date']}; credit: {payload.get('copyright', 'see APOD entry')}")
    else:
        st.link_button("Open APOD video", payload["url"])
    st.write(payload["explanation"])
    st.caption("Images may have third-party copyright. Preserve the per-entry credit and review reuse rights.")


def finance_view():
    st.subheader("Pakistan Stock Exchange Analytics")
    st.info("Default: synthetic KSE-100-style data from Day 46, not historical PSX observations.")
    upload = st.file_uploader("Optional historical CSV with Date and Close columns", type="csv")
    try:
        if upload is not None:
            frame = clean_prices(pd.read_csv(upload))
            st.caption("User-supplied CSV: source, license and authenticity are not verified by this app.")
        else:
            frame = cached_prices()
        window = st.slider("Rolling window (observations)", 2, 60, 20)
        frame = price_features(frame, window)
    except (ValueError, OSError, pd.errors.ParserError) as exc:
        st.error(f"Cannot analyze this CSV: {exc}")
        return
    # Simple charts retain their full historical context for drawdown and rolling windows.
    indexed = frame.set_index("Date")
    st.line_chart(indexed[["Close", "moving_average"]])
    st.caption("Prices and rolling mean; rolling calculations use observations, not calendar days.")
    st.line_chart(indexed[["daily_return"]])
    st.caption("Daily return = current close / previous close - 1; first observation is undefined.")
    st.line_chart(indexed[["rolling_volatility"]])
    st.caption("Rolling return standard deviation × √252, an illustrative annualization assumption.")
    st.area_chart(indexed[["drawdown"]])
    st.caption("Drawdown = close / running maximum - 1. This is descriptive analysis, not investment guidance.")
    st.dataframe(frame.tail(10), hide_index=True)


def ml_view():
    st.subheader("Machine Learning Lab")
    st.info("Synthetic house-price demonstration; output uses arbitrary currency units.")
    bundle = cached_house()
    with st.form("house_prediction"):
        area = st.number_input("Area (m²)", 40.0, 240.0, 120.0)
        bedrooms = st.number_input("Bedrooms", 1, 5, 3, step=1)
        age = st.number_input("Age (years)", 0.0, 60.0, 10.0)
        submitted = st.form_submit_button("Predict price")
    if submitted:
        try:
            frame = pd.DataFrame([{"area_m2": area, "bedrooms": bedrooms, "age_years": age}])
            st.metric("Predicted price (arbitrary units)", f"{predict_house(bundle, frame)[0]:,.0f}")
        except ValueError as exc:
            st.error(str(exc))
    metrics = bundle["metrics"]
    left, right = st.columns(2)
    left.metric("Held-out RMSE", f"{metrics['test_rmse']:,.0f}")
    right.metric("Held-out R²", f"{metrics['test_r2']:.3f}")
    st.caption(f"Selected using training CV: {metrics['selected_model']}. Test rows: {metrics['test_rows']}.")
    st.dataframe(bundle["comparison"], hide_index=True)
    chart = pd.DataFrame({"Actual": np.asarray(bundle["y_test"]), "Predicted": bundle["prediction"]})
    st.scatter_chart(chart, x="Actual", y="Predicted")
    estimator = bundle["pipeline"].steps[-1][1]
    if hasattr(estimator, "feature_importances_"):
        importance = estimator.feature_importances_
        label = "Impurity importance"
    else:
        # Standardize coefficients by training feature spread for a simple comparable scale.
        from .data import house_data
        from sklearn.model_selection import train_test_split
        x, y = house_data()
        x_train, _, _, _ = train_test_split(x, y, test_size=.2, random_state=42)
        importance = np.abs(estimator.coef_ * x_train.std().to_numpy())
        label = "Absolute coefficient × training feature standard deviation"
    st.bar_chart(pd.DataFrame({label: importance}, index=bundle["features"]))
    st.caption(f"{label}. Describes model association, not causal effects. See Day 68 for SHAP.")
    st.write("The complete imputer and estimator are saved together. Named columns are validated and "
             "ordered before prediction; model choice uses training folds, then the held-out test is scored.")


def eo_view():
    st.subheader("Earth Observation lab")
    st.warning("Educational synthetic land-cover simulation; no satellite observations are shown.")
    path = ROOT / "D70/outputs/landcover_map.png"
    if path.exists():
        st.image(str(path), caption="Day 70: synthetic RGB, synthetic labels and classified map with legend")
        metadata = ROOT / "D70/outputs/eo_metrics.json"
        if metadata.exists():
            import json
            st.json(json.loads(metadata.read_text(encoding="utf-8")))
    else:
        st.write("Run D70/day70_eo_ml.ipynb from top to bottom to generate the map and metadata.")
