"""Data Quality Checker - upload CSV/Excel and see quality problems."""
import pandas as pd
import streamlit as st
from checker import check_data, clean_data

st.title("Data Quality Checker")
st.write("Upload a CSV or Excel file. This tool checks missing values and duplicate rows.")

uploaded = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])

if uploaded is not None:
    df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
    result = check_data(df)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total rows", result["total_rows"])
    col2.metric("Total columns", result["total_columns"])
    col3.metric("Missing values", result["total_missing"])
    col4.metric("Duplicate rows", result["duplicate_rows"])

    st.subheader("Missing values in each column")
    st.dataframe(pd.DataFrame(
        {"Column": list(result["missing_by_column"].keys()),
         "Missing values": list(result["missing_by_column"].values())}
    ))

    st.subheader("Your data")
    st.dataframe(df)

    cleaned = clean_data(df)
    st.download_button(
        "Download cleaned CSV (duplicates removed)",
        cleaned.to_csv(index=False),
        file_name="cleaned_data.csv",
        mime="text/csv",
    )
else:
    st.info("No file yet. Try the sample_data.csv file from this project.")
