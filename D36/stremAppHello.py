import streamlit as st
import pandas as pd

app_title = "My First Beep Boop App"
app_heading = "Welcome to My Beep Boop App"
app_author = "ABDUL WAHAB"
app_description = "This is a simple Streamlit app to demonstrate basic features."


st.title(app_title)
st.subheader(app_heading)
st.write(f"Author: **{app_author}**")
st.write(app_description)
name= st.text_input("Enter your name:")
if name=="":
    st.write("Please enter your name above.")
else:
    st.write(f"Hello, _{name}_! Welcome to the _{app_title}_.")
data = {
    "EmployeeID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 
                   11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "Name": ["Alice Khan", "Bilal Ahmed", "Sana Mir", "Omar Farooq", "Hina Tariq",
             "Zain Malik", "Fatima Iqbal", "Kamran Ali", "Rabia Nasir", "Ahmed Raza",
             "Ayesha Javed", "Shahid Khan", "Maryam Sohail", "Imran Qureshi", "Sana Sheikh",
             "Asim Rafiq", "Nida Farhan", "Tariq Jamil", "Zara Iqbal", "Danish Ali"],
    "Age": [29, 34, 27, 41, 31, 38, 26, 45, 32, 36, 
            28, 39, 30, 44, 25, 37, 33, 42, 29, 35],
    "Department": ["IT", "HR", "Marketing", "Sales", "IT", "Sales", "Marketing", "HR", "IT", "Sales",
                   "Marketing", "HR", "IT", "Sales", "Marketing", "IT", "HR", "Sales", "Marketing", "IT"],
    "Salary": [75000.0, 50000.0, 62000.0, 88000.0, 71000.0,
               92000.0, 60000.0, 55000.0, 78000.0, 87000.0,
               63000.0, 52000.0, 74000.0, 91000.0, 58000.0,
               77000.0, 54000.0, 89000.0, 61000.0, 76000.0],
    "JoiningDate": ["2018-04-23", "2015-09-10", "2020-01-15", "2012-06-30", "2019-11-22",
                    "2013-03-18", "2021-07-05", "2010-12-12", "2017-08-09", "2014-05-25",
                    "2019-02-14", "2011-09-21", "2016-03-30", "2012-10-17", "2022-01-12",
                    "2013-07-28", "2015-06-06", "2011-04-01", "2018-11-11", "2014-09-03"]
}
df=pd.DataFrame(data)
col1, col2 = st.columns(2)
with col1:
    st.write("**Employee Data Table:**")
    st.dataframe(df)
with col2:
    st.write("**Employee Data Summary:**")
    st.write(df.describe())
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Average Salary", value=f"${df['Salary'].mean():,.2f}")
with col2:
    st.metric(label="Total Employees", value=df.shape[0])



# import streamlit as st
# col1, col2 = st.columns(2)
# with col1:
#     st.write("Left column \n sfiuhsisjfnsn \n dgiidogmomgdogsfiuhsisjfnsn \n dgiidogmomgdog")
# with col2:
#     st.write("Right column \n sfiuhsisjfnsn \n dgiidogmomgdog\n sfiuhsisjfnsn \n dgiidogmomgdog")
# st.title("My App")          # big bold title
# st.header("Section 1")      # section heading
# st.subheader("Sub-section") # smaller heading
# st.text("Plain text here")  # monospace, no formatting
# st.markdown("**Bold** and *italic*")  # full Markdown support
# name = st.text_input("Enter your name:")
# st.write(f"You entered: {name}")
# import pandas as pd
# df = pd.DataFrame({"Name": ["Ali", "Sara"], "Score": [88, 95]})
# st.dataframe(df)
# st.write(df)
# import streamlit as st
# import pandas as pd

# st.write("A plain string")                        # → text
# st.write(3.14)                                    # → number
# st.write(True)                                    # → boolean
# st.write({"name": "Ali", "score": 90})            # → JSON viewer
# st.write([1, 2, 3])                               # → list
# st.write(pd.DataFrame({"A": [1,2], "B": [3,4]})) # → table
# # Everything inside st.sidebar goes to the LEFT panel
# with st.sidebar:
#     st.title("⚙️ Controls")
#     city = st.selectbox("Select city:", ["Lahore", "Karachi","ISL","UGANDA"])
#     show_raw = st.checkbox("Show raw data")

# # Main area uses the values from sidebar
# st.write(f"You selected: {city}")
# with st.expander("📋 Show raw data"):
#     st.dataframe(df)

# with st.expander("ℹ️ About this app"):
#     st.markdown("This app was built using Python and Streamlit.")