"""Space, Finance & AI Analytics Dashboard. Offline demonstrations by default."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import streamlit as st
from modules import nasa, psx, ml, earth

st.set_page_config(page_title="Space, Finance & AI", page_icon="🛰️", layout="wide")
st.title("Space, Finance & AI Analytics Dashboard")
st.write("Four independent learning labs · Python roadmap capstone")
st.caption("Default datasets and images are synthetic demonstrations. Live NASA access is optional. "
           "The dashboard does not infer a relationship between space events and market prices.")
selection = st.sidebar.radio("Explore a module", ["NASA Space Explorer", "PSX Analytics", "Machine Learning Lab", "Earth Observation"])
views = {"NASA Space Explorer": nasa.render, "PSX Analytics": psx.render,
         "Machine Learning Lab": ml.render, "Earth Observation": earth.render}
views[selection]()
with st.sidebar.expander("Run and review"):
    st.write("See D76/capstone/README.md, DATA_SOURCES.md, and ROADMAP_CHECKLIST.md in the repository.")
