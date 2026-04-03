import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import time

#loading Large dataset
@st.cache_data
def load_data():
    data = pd.read_csv("largeData.csv")
    return data

@st.cache_data
def filter_data(data, gender, section, exam_type, teacher, drop_missing):
    filtered_data = data.copy()
    if drop_missing:
        filtered_data = filtered_data.dropna()
    if gender != "All":
        filtered_data = filtered_data[filtered_data["gender"] == gender]
    if section != "All":
        filtered_data = filtered_data[filtered_data["class"] == section]
    if exam_type != "All":
        filtered_data = filtered_data[filtered_data["exam_type"] == exam_type]
    if teacher != "All":
        filtered_data = filtered_data[filtered_data["teacher"] == teacher]
    return filtered_data

if "filter_count" not in st.session_state:
    st.session_state.filter_count = 0

st.set_page_config(page_title="Progress Dashboard", layout="wide")
st.title("Progress Dashboard")
st.caption("This dashboard demonstrates the use of caching and session state in Streamlit.")

chache_data = st.checkbox("Cache Data", value=True)
if chache_data:
    st.write("Loading data with caching...")
    t0=time.time()
    with st.spinner("Loading data..."):
        data = load_data()
    t1=time.time()
else:
    st.write("Loading data without caching...")
    t0=time.time()
    with st.spinner("Loading data..."):
        time.sleep(3)  # Simulate loading time
    data = pd.read_csv("largeData.csv")
    t1=time.time()
st.success(f"Data loaded in {t1-t0:.2f} seconds and mode is {'cached' if chache_data else 'not cached'}")

with st.sidebar:
    st.header("Settings")
    gender = st.selectbox("Select Gender", options=["All"] + list(data["gender"].unique()))
    section = st.selectbox("Select Section", options=["All"] + sorted(list(data["class"].unique())))
    exam_type = st.selectbox("Select Exam Type", options=["All"] + sorted(list(data["exam_type"].unique())))
    teacher = st.selectbox("Select Teacher", options=["All"] + sorted(list(data["teacher"].unique())))
    drop_missing = st.checkbox("Drop Missing Values", value=False)
    st.write(f"Filters applied: {st.session_state.filter_count} times")
    
with st.expander("Raw Data Summary"):
    st.subheader("Data Overview")
    col1,col2=st.columns(2)
    with col1:
        st.metric(label="ROW COUNT", value=data.shape[0])
    with col2:
        st.metric(label="COLUMN COUNT", value=data.shape[1])
    st.subheader("Raw Data")
    st.dataframe(data.head(15))
    
with st.expander("Filter Data!"):
    st.session_state.filter_count += 1
    filtered_data = filter_data(data, gender, section, exam_type, teacher, drop_missing)
    
    st.subheader("Filtered Data")
    col1,col2=st.columns(2)
    with col1:
        st.metric(label="ROW COUNT", value=filtered_data.shape[0])
    with col2:
        st.metric(label="COLUMN COUNT", value=filtered_data.shape[1])
    st.dataframe(filtered_data.head(15))
    
with st.expander("Show Summary Statistics"):
    filtered_data = filter_data(data, gender, section, exam_type, teacher, drop_missing)
    st.subheader("Summary Statistics")
    st.write(filtered_data.describe())
    
with st.expander("Show Plot of Reading Scores"):
    filtered_data = filter_data(data, gender, section, exam_type, teacher, drop_missing)
    st.subheader("Reading Score Distribution")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(filtered_data["reading_score"], bins=20, color="red", edgecolor="black")
    ax.set_title("Reading Score Distribution")
    ax.set_xlabel("Reading Score")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

with st.expander("Show Plot of Math Scores by Gender"):
    filtered_data = filter_data(data, gender, section, exam_type, teacher, drop_missing)
    st.subheader("Math Scores by Gender")
    male_scores = data[data["gender"] == "Male"]["math_score"].dropna()
    female_scores = data[data["gender"] == "Female"]["math_score"].dropna()
    if len(male_scores) > 0 and len(female_scores) > 0:
        fig, ax = plt.subplots(figsize=(10, 6), facecolor='#f0f2f6')
        parts = ax.violinplot([male_scores, female_scores], positions=[1, 2], showmeans=True, showmedians=True)
        colors = ['#1f77b4', '#ff7f0e'] 
        for i, pc in enumerate(parts['bodies']):
            pc.set_facecolor(colors[i])
            pc.set_alpha(0.7)
            pc.set_edgecolor('black')
            pc.set_linewidth(1.5)

        parts['cmeans'].set_color('red')
        parts['cmeans'].set_linewidth(2)
        parts['cmedians'].set_color('green')
        parts['cmedians'].set_linewidth(2)
        
        ax.set_xticks([1, 2])
        ax.set_xticklabels(["Male", "Female"], fontsize=12, fontweight='bold')
        ax.set_ylabel("Math Score", fontsize=12, fontweight='bold')
        ax.set_title("Math Scores by Gender", fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_facecolor('#ffffff')
        
        from matplotlib.lines import Line2D
        legend_elements = [Line2D([0], [0], color='red', lw=2, label='Mean'),
                          Line2D([0], [0], color='green', lw=2, label='Median')]
        ax.legend(handles=legend_elements, loc='upper right')
        st.pyplot(fig)
    else:
        st.warning("Not enough data for both genders")

if st.button("Export Filtered Data"):
    filtered_data = filter_data(data, gender, section, exam_type, teacher, drop_missing)
    filtered_data.to_csv("filtered_data.csv", index=False)
    st.success("Filtered data exported to filtered_data.csv")




# import streamlit as st
# import time


# # Initialize step
# if "step" not in st.session_state:
#     st.session_state.step = 1

# if st.session_state.step == 1:
#     st.title("Step 1: Enter Name")
#     name = st.text_input("Name")
#     if st.button("Next") and name:
#         st.session_state.name = name
#         st.session_state.step = 2
#         st.rerun()

# elif st.session_state.step == 2:
#     st.title("Step 2: Confirm")
#     st.write(f"Hello, {st.session_state.name}!")
#     if st.button("Start Over"):
#         st.session_state.step = 1
#         st.rerun()
#     else:
#         if st.button("Next Step"):
#             st.session_state.step = 3
#             st.rerun()
# elif st.session_state.step == 3:
#     st.title("Step 3: Final Step")
#     st.write(f"Welcome to the final step, {st.session_state.name}!")
#     st.write("This is the end of the process.")
#     # st.spinner example
#     with st.spinner("Loading data..."):
#         #add 3 sec delay here to simulate loading time
#         time.sleep(3)
#     st.success("Done!")
#     if st.button("Start Over"):
#         st.session_state.step = 1
#         st.rerun()
#     print("Process completed.")