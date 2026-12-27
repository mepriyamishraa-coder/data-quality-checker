# Data Quality Checker

A simple tool to check CSV or Excel data before making a report.

## Problem
Data often has missing values and duplicate rows. If we use this data directly, the report becomes wrong.

## What this project does
- Upload a CSV or Excel file
- Shows total rows and total columns
- Shows missing values in each column
- Shows duplicate rows
- Downloads a cleaned CSV with duplicate rows removed

## Tools
Python, pandas, Streamlit

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```
Then upload `sample_data.csv` to test.

## Sample result
Sample data has 6 rows, 5 columns, 3 missing values and 1 duplicate row.
