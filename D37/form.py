import streamlit as st
from datetime import date
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Profile Form", layout="centered")

SKILL_OPTIONS = ["Python", "Pandas", "SQL", "Machine Learning", "APIs", "Streamlit", "NumPy", "Visualization"]
LEVEL_OPTIONS = ["Beginner", "Intermediate", "Advanced"]
DATA_FILE = Path("DEVELOPER DATA.csv")

st.title("Developer Profile Form")
st.markdown("Fill in your details and we'll generate a summary.")
st.divider()

with st.sidebar:
    st.header("Options")
    form_mode = st.selectbox("Form Mode", ["Basic", "Advanced"])
    live_preview = st.toggle("Live preview", value=True)
    show_uploaded_csv = st.toggle("Show uploaded CSV data", value=False)
    st.caption("Use Advanced mode to enable salary range and CSV upload.")

name = st.text_input("Full Name", placeholder="e.g. Abdul Wahab")
age = st.slider("Age", min_value=16, max_value=60, value=18)
level = st.selectbox("Skill Level", LEVEL_OPTIONS)
skills = st.multiselect("Select Your Skills", SKILL_OPTIONS)
start_date = st.date_input("When did you start coding?", value=date(2023, 1, 1))
dob= st.date_input("Date of Birth", value=date(2000, 1, 1))
salary_demand = None
resume = None
if form_mode == "Advanced":
    salary_demand = st.slider("Expected Salary (PKR)", min_value=20000, max_value=500000, value=(25000, 80000),step=5000)
    resume = st.file_uploader("Upload CSV (optional)", type=["csv"])

if resume is not None and show_uploaded_csv:
    resume_preview_df = pd.read_csv(resume)
    with st.expander("Uploaded CSV Data (Full)", expanded=True):
        st.dataframe(resume_preview_df, use_container_width=True)

st.divider()

if live_preview:
    st.subheader("Live Preview")
    st.write(f"Name: {name or 'Not provided'}")
    st.write(f"Skill Level: {level}")
    st.write(f"Selected Skills: {', '.join(skills) if skills else 'None'}")
    st.write(f"Mode: {form_mode}")
    st.divider()

if st.button("Generate Profile Summary"):
    errors = []
    if ""==name.strip():
        errors.append("Name cannot be empty.")
    if not skills:
        errors.append("Please select at least one skill.")
    if errors:
        for error in errors:
            st.error(error)
    else:
        salary_min = ""
        salary_max = ""
        if salary_demand is not None:
            salary_min, salary_max = salary_demand

        profile_record = {
            "name": name.strip(),
            "age": age,
            "skill_level": level,
            "skills": ", ".join(skills),
            "started_coding_on": start_date.strftime('%Y-%m-%d'),
            "date_of_birth": dob.strftime('%Y-%m-%d'),
            "salary_min_pkr": salary_min,
            "salary_max_pkr": salary_max,
            "form_mode": form_mode,
            "resume_uploaded": resume is not None,
            "saved_on": date.today().strftime('%Y-%m-%d')
        }
        pd.DataFrame([profile_record]).to_csv(DATA_FILE, mode="a", index=False, header=not DATA_FILE.exists())

        st.success("Profile Complete:")
        st.info(f"Saved to {DATA_FILE.name}")
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {name}")
            st.write(f"**Age:** {age}")
            st.write(f"**Skill Level:** {level}")
        with col2:
            st.write(f"**Skills:** {', '.join(skills)}")
            st.write(f"**Started Coding On:** {start_date.strftime('%Y-%m-%d')}")
            st.write(f"**Date of Birth:** {dob.strftime('%Y-%m-%d')}")
            # age2=(date.today() - dob).days // 365
            # st.write(f"**Calculated Age:** {age2} years")
        if salary_demand is not None:
            st.write(f"**Expected Salary:** {salary_demand[0]} - {salary_demand[1]} PKR")
        if resume is not None and show_uploaded_csv:
            st.write("**Uploaded CSV Data:**")
            st.dataframe(resume_preview_df, use_container_width=True)
















# import streamlit as st

# language = st.selectbox(
#     "What is your favourite language?",
#     ["Python", "JavaScript", "Rust", "Go"]
# )

# st.write(f"You chose: {language}")
# skills = st.multiselect(
#     "Select your skills",
#     ["Python", "Pandas", "SQL", "Machine Learning", "APIs"]
# )

# st.write(f"You selected {len(skills)} skill(s): {skills}")
# age = st.slider("Your age", min_value=18, max_value=60)

# st.write(f"Age selected: {age}")
# salary_range = st.slider(
#     "Salary range (PKR)",
#     min_value=20000,
#     max_value=500000,
#     value=(50000, 150000)   # tuple = default range
# )

# st.write(f"Min: {salary_range[0]} | Max: {salary_range[1]}")
# from datetime import date

# dob = st.date_input("Date of birth", value=date(2000, 1, 1))

# st.write(f"You were born on: {dob}")
# uploaded_file = st.file_uploader("Upload a CSV", type=["csv"])

# if uploaded_file is not None:
#     import pandas as pd
#     df = pd.read_csv(uploaded_file)
#     st.dataframe(df)
# else:
#     st.info("Please upload a file to continue.")
#     name = st.text_input("Enter your name", placeholder="e.g. Abdul Wahab")

# budget = st.number_input("Monthly budget (PKR)", min_value=10, step=1000)
# st.success("All good!")       # green box
# st.warning("Missing input")   # yellow box  
# st.error("Something broke")   # red box
# st.info("Please fill form")   # blue box