"""Day 72 - Caching and secrets.

Overview: cache serializable API/CSV data and share a reusable model resource.
Imports/implementation: roadmap_utils.ui uses st.cache_data, st.cache_resource,
and st.secrets; examine its small cached_apod, cached_prices and cached_house functions.
Preparation: Day 46 CSV and generated star field support a fully offline run.
Verification: repeated requests reuse caches until TTL expires or caches are cleared.
Practice 1: change the CSV cache TTL in a copy and explain the freshness tradeoff.
Practice 2: mock a NASA 429 response and verify the explicit offline source label.
Summary: cache_data stores copied results; cache_resource shares an object across
sessions, so treat the trained estimator as read-only. Never display credentials.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import streamlit as st
from roadmap_utils.ui import nasa_view, finance_view, cached_house

st.set_page_config(page_title="Day 72 - Cache and Secrets Lab", page_icon="🔑", layout="wide")
st.title("Day 72 · Cache and Secrets Lab")
st.write("API metadata is cached for one hour, the bundled CSV for ten minutes, and the trained model "
         "as a shared resource. Offline mode starts enabled. Live APOD needs your own NASA_API_KEY.")
if st.sidebar.button("Clear cached results and model resource"):
    st.cache_data.clear()
    st.cache_resource.clear()
    st.success("Caches cleared; they refill on the next request.")
nasa_view()
finance_view()
with st.expander("Cached model resource"):
    st.json(cached_house()["metrics"])
with st.expander("Learning notes and independent practice"):
    st.write(__doc__)
