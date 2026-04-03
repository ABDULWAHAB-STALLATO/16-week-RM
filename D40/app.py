import io
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="CSV Chart Viewer", page_icon="📊", layout="wide")

st.markdown(
    """
    <style>
    .main {background: linear-gradient(180deg, #f8fbff 0%, #eef4ff 100%);}
    .block-container {padding-top: 1.5rem; padding-bottom: 1.5rem;}
    h1, h2, h3 {color: #1f2a44;}
    div[data-testid="stMetricValue"] {color: #0f766e;}
    div[data-testid="stDataFrame"] {border-radius: 10px; overflow: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("CSV Chart Viewer")
st.caption("Upload a CSV, clean values, and create beautiful charts quickly.")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)
    total_rows = df.shape[0]

    if total_rows > 100000:
        st.warning("Large dataset detected (>100,000 rows). Chart rendering may be slower.")

    col1, col2 = st.columns(2)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])

    st.subheader("Data Preview")
    #add option to show table or not
    show_uploaded_csv = st.checkbox("Show uploaded CSV data", value=True)
    if show_uploaded_csv:
        st.dataframe(df.head(10), use_container_width=True)
        st.write(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    all_cols = df.columns.tolist()

    if len(numeric_cols) == 0:
        st.warning("No numeric columns found in this CSV.")
    else:
        st.subheader("Chart Settings")
        
        #add option to fill na values of numeric columns with mean
        fill_na_with_mean = st.checkbox("Fill missing values with mean", value=False)
        if fill_na_with_mean:
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
            st.success("Filled missing values with mean for numeric columns.")

        x_col = st.selectbox("X axis", all_cols)
        y_col = st.selectbox("Y axis", numeric_cols)
        x_unique_count = int(df[x_col].nunique(dropna=True))
        x_missing_count = int(df[x_col].isna().sum())
        y_missing_count = int(df[y_col].isna().sum())

        if x_missing_count > 0 or y_missing_count > 0:
            st.warning(
                f"Selected columns contain missing values (X: {x_missing_count}, Y: {y_missing_count}). "
                "This can affect chart accuracy."
            )

        if x_unique_count == 0:
            st.error("Selected X axis has no valid values to plot.")
            st.stop()

        if df[y_col].dropna().empty:
            st.error("Selected Y axis has no valid numeric values to plot.")
            st.stop()

        #add option if uer want all 4 types of charts
        plot_all_charts = st.checkbox("Plot all chart types")
        if plot_all_charts:
            if x_unique_count > 50:
                st.warning(
                    f"X axis has {x_unique_count} unique values. Bar chart is best below 50 categories "
                    "for readability."
                )

            fig, axes = plt.subplots(2, 2, figsize=(15, 10))
            # Top-left: Line chart
            axes[0, 0].plot(df[x_col], df[y_col], color="#2563eb", linewidth=2.2)
            axes[0, 0].set_title(f"Line: {y_col} vs {x_col}")
            axes[0, 0].set_xlabel(x_col)
            axes[0, 0].set_ylabel(y_col)
            axes[0, 0].spines["top"].set_visible(False)
            axes[0, 0].spines["right"].set_visible(False)
            axes[0, 0].grid(alpha=0.18, linestyle="--")

            # Top-right: Bar chart
            axes[0, 1].bar(df[x_col], df[y_col], color="#0f766e", edgecolor="#0b5f57")
            axes[0, 1].set_title(f"Bar: {y_col} vs {x_col}")
            axes[0, 1].set_xlabel(x_col)
            axes[0, 1].set_ylabel(y_col)
            axes[0, 1].spines["top"].set_visible(False)
            axes[0, 1].spines["right"].set_visible(False)
            axes[0, 1].grid(axis="y", alpha=0.18, linestyle="--")

            # Bottom-left: Scatter chart
            axes[1, 0].scatter(df[x_col], df[y_col], alpha=0.75, color="#f97316", edgecolor="white", linewidth=0.5)
            axes[1, 0].set_title(f"Scatter: {y_col} vs {x_col}")
            axes[1, 0].set_xlabel(x_col)
            axes[1, 0].set_ylabel(y_col)
            axes[1, 0].spines["top"].set_visible(False)
            axes[1, 0].spines["right"].set_visible(False)
            axes[1, 0].grid(alpha=0.18, linestyle="--")

            # Bottom-right: Histogram
            axes[1, 1].hist(df[y_col], bins=20, color="#7c3aed", edgecolor="white")
            axes[1, 1].set_title(f"Histogram of {y_col}")
            axes[1, 1].set_xlabel(y_col)
            axes[1, 1].set_ylabel("Frequency")
            axes[1, 1].spines["top"].set_visible(False)
            axes[1, 1].spines["right"].set_visible(False)
            axes[1, 1].grid(axis="y", alpha=0.18, linestyle="--")

            plt.tight_layout()
            st.pyplot(fig)  
            plt.close(fig)
            csv_buffer = io.StringIO()
            df.to_csv(csv_buffer, index=False)
            csv_string = csv_buffer.getvalue()
            st.download_button(
            label="⬇ Download Cleaned CSV",
            data=csv_string,
            file_name="cleaned_data.csv",
            mime="text/csv")
        else:
            chart_type = st.selectbox("Chart type",["Line", "Bar", "Scatter", "Histogram"])
            if st.button("Generate Chart"):
                if chart_type == "Bar" and x_unique_count > 50:
                    st.warning(
                        f"Bar chart warning: X axis has {x_unique_count} categories (> 50). "
                        "Please filter data or choose another chart type for better readability."
                    )

                if chart_type in ["Line", "Scatter"] and total_rows > 50000:
                    st.warning("Large row count for this chart type may reduce performance.")

                fig, ax = plt.subplots(figsize=(10, 5))

                if chart_type == "Line":
                    ax.plot(df[x_col], df[y_col], color="#2563eb", linewidth=2.2)
                    ax.grid(alpha=0.18, linestyle="--")

                elif chart_type == "Bar":
                    ax.bar(df[x_col], df[y_col], color="#0f766e", edgecolor="#0b5f57")
                    ax.grid(axis="y", alpha=0.18, linestyle="--")

                elif chart_type == "Scatter":
                    ax.scatter(df[x_col], df[y_col], alpha=0.75, color="#f97316", edgecolor="white", linewidth=0.5)
                    ax.grid(alpha=0.18, linestyle="--")

                elif chart_type == "Histogram":
                    ax.hist(df[y_col], bins=20, color="#7c3aed", edgecolor="white")
                    ax.set_xlabel(y_col)
                    ax.grid(axis="y", alpha=0.18, linestyle="--")

                ax.set_title(f"{chart_type}: {y_col} vs {x_col}")
                ax.set_xlabel(x_col)
                ax.set_ylabel(y_col)
                ax.spines["top"].set_visible(False)
                ax.spines["right"].set_visible(False)
                st.pyplot(fig)
                plt.close(fig)
                
                csv_buffer = io.StringIO()
                df.to_csv(csv_buffer, index=False)
                csv_string = csv_buffer.getvalue()
                st.download_button(
                label="⬇ Download Cleaned CSV",
                data=csv_string,
                file_name="cleaned_data.csv",
                mime="text/csv")
else:
    st.info("Please upload a CSV file to begin.")





# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt

# st.title("CSV Chart Viewer")

# uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

# if uploaded_file is not None:

#     df = pd.read_csv(uploaded_file)
#     cleaned_df = df.copy()

#     st.subheader("Data Cleaning")
#     missing_rows = int(cleaned_df.isna().any(axis=1).sum())

#     if missing_rows > 0:
#         st.write(f"Rows with missing values: {missing_rows}")
#         if st.checkbox("Drop rows with missing values"):
#             rows_before = cleaned_df.shape[0]
#             cleaned_df = cleaned_df.dropna()
#             rows_after = cleaned_df.shape[0]
#             st.success(f"Dropped {rows_before - rows_after} row(s) with missing values")
#     else:
#         st.write("No rows with missing values found.")

#     csv_data = cleaned_df.to_csv(index=False).encode("utf-8")
#     file_name = uploaded_file.name.rsplit(".", 1)[0]
#     st.download_button(
#         "Download cleaned CSV",
#         data=csv_data,
#         file_name=f"{file_name}_cleaned.csv",
#         mime="text/csv"
#     )

#     st.subheader("Data Preview")
#     st.dataframe(cleaned_df.head(10))

#     st.write(f"Shape: {cleaned_df.shape[0]} rows x {cleaned_df.shape[1]} columns")

#     numeric_cols = cleaned_df.select_dtypes(include="number").columns.tolist()
#     all_cols = cleaned_df.columns.tolist()

#     if len(numeric_cols) == 0:
#         st.warning("No numeric columns found in this CSV.")
#     else:
#         st.subheader("Chart Settings")

#         x_col = st.selectbox("X axis", all_cols)
#         y_col = st.selectbox("Y axis", numeric_cols)

#         chart_type = st.selectbox(
#             "Chart type",
#             ["Line", "Bar", "Scatter", "Histogram"]
#         )

#         if st.button("Generate Chart"):

#             fig, ax = plt.subplots(figsize=(10, 5))

#             if chart_type == "Line":
#                 ax.plot(cleaned_df[x_col], cleaned_df[y_col])

#             elif chart_type == "Bar":
#                 ax.bar(cleaned_df[x_col], cleaned_df[y_col])

#             elif chart_type == "Scatter":
#                 ax.scatter(cleaned_df[x_col], cleaned_df[y_col], alpha=0.6)

#             elif chart_type == "Histogram":
#                 ax.hist(cleaned_df[y_col], bins=20)
#                 ax.set_xlabel(y_col)

#             ax.set_title(f"{chart_type}: {y_col} vs {x_col}")
#             ax.set_xlabel(x_col)
#             ax.set_ylabel(y_col)
#             ax.spines["top"].set_visible(False)
#             ax.spines["right"].set_visible(False)

#             st.pyplot(fig)

# else:
#     st.info("Please upload a CSV file to begin.")
# # import streamlit as st
# # import pandas as pd
# # import matplotlib.pyplot as plt

# # st.title("Matplotlib in Streamlit")

# # df = pd.DataFrame({
# #     "Region": ["North", "South", "East", "West"],
# #     "Sales": [42000, 38000, 51000, 46000]
# # })

# # fig, ax = plt.subplots(figsize=(8, 4))
# # ax.bar(df["Region"], df["Sales"], color="lightcoral", edgecolor="black")
# # ax.set_title("Sales by Region")
# # ax.set_xlabel("Region")
# # ax.set_ylabel("Sales ($)")
# # ax.spines["top"].set_visible(False)
# # ax.spines["right"].set_visible(False)

# # st.pyplot(fig)
# # import streamlit as st
# # import pandas as pd

# # st.title("Simple Sales Chart")

# # df = pd.DataFrame({
# #     "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
# #     "Sales": [4200, 4800, 5100, 4700, 5300],
# #     "Profit": [800, 950, 1100, 900, 1200]
# # })

# # st.dataframe(df)

# # st.line_chart(df.set_index("Month"))


# # # import streamlit as st
# # # import matplotlib.pyplot as plt
# # # import pandas as pd

# # # df = pd.DataFrame({
# # #     "month": ["Jan", "Feb", "Mar", "Apr"],
# # #     "sales": [4200, 4800, 5100, 4700]
# # # })

# # # fig, ax = plt.subplots(figsize=(8, 4))
# # # ax.hist(df["month"], weights=df["sales"], bins=len(df["month"]), edgecolor="orange", color="lightblue")
# # # ax.set_title("Monthly Sales")
# # # ax.set_xlabel("Month")
# # # ax.set_ylabel("Sales")

# # # st.pyplot(fig)