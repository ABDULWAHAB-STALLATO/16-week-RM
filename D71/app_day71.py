"""Day 71 - ML app: imports, preparation, prediction, visualization and checks.

Overview: serve a reproducible synthetic house-price model with named inputs.
Required imports and the train/load workflow are in roadmap_utils.ml/ui.
Run: python -m streamlit run D71/app_day71.py
Practice 1: add a validation message for a proposed sixth bedroom in a copy.
Practice 2: explain the actual-versus-predicted scatter for five held-out rows.
Summary: keep the full preprocessing pipeline with its feature contract.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import streamlit as st
from roadmap_utils.ui import ml_view

st.set_page_config(page_title="Day 71 - House Price Lab", page_icon="🏠", layout="wide")
st.title("Day 71 · House Price Lab")
ml_view()
with st.expander("Learning notes and independent practice"):
    st.write(__doc__)
