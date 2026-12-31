import pandas as pd
import os

# Step 1: Load original and cleaned datasets

original_file = "data/Online Retail.xlsx"
cleaned_file = "data/cleaned_sales.csv"

original_df = pd.read_excel(original_file)
cleaned_df = pd.read_csv(cleaned_file)

# Step 2: Create output folder

os.makedirs("outputs", exist_ok=True)

# Step 3: Calculate dataset information

original_rows = len(original_df)
cleaned_rows = len(cleaned_df)

original_columns = len(original_df.columns)
cleaned_columns = len(cleaned_df.columns)

original_missing = original_df.isnull().sum().sum()
cleaned_missing = cleaned_df.isnull().sum().sum()

original_duplicates = original_df.duplicated().sum()
cleaned_duplicates = cleaned_df.duplicated().sum()

removed_rows = original_rows - cleaned_rows

# Step 4: Generate report

report = f"""
====================================
       DATA CLEANING REPORT
====================================

ORIGINAL DATASET
----------------
Total Rows: {original_rows}
Total Columns: {original_columns}
Missing Values: {original_missing}
Duplicate Rows: {original_duplicates}

CLEANED DATASET
---------------
Total Rows: {cleaned_rows}
Total Columns: {cleaned_columns}
Missing Values: {cleaned_missing}
Duplicate Rows: {cleaned_duplicates}

CLEANING SUMMARY
----------------
Rows Removed: {removed_rows}

====================================
       END OF REPORT
====================================
"""

# Step 5: Save report

with open("outputs/data_quality_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print(report)
print("Data quality report generated successfully!")
