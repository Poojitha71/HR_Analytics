
import pandas as pd
from pathlib import Path

# Locate project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load employee dataset
file_path = PROJECT_ROOT / "dataset" / "hr_employee_data.csv"

df = pd.read_csv(file_path)

# 1. Display first five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# 2. Display last five records
print("\n--- LAST FIVE RECORDS ---")
print(df.tail())

# 3. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 4. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 5. Dataset information
print("\n--- DATASET INFORMATION ---")
df.info()

# 6. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 7. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 8. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())



# ==========================================
# ADDITIONAL DATA VALIDATION
# ==========================================

# 1. Convert Joining_Date into datetime
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"],
    errors="coerce"
)

print("\n--- DATE DATA TYPE ---")
print(df["Joining_Date"].dtype)

# 2. Check duplicate Employee IDs
print("\n--- DUPLICATE EMPLOYEE IDs ---")
print(df["Employee_ID"].duplicated().sum())

# 3. Check invalid age values
print("\n--- INVALID AGE RECORDS ---")
print(((df["Age"] < 18) | (df["Age"] > 60)).sum())

# 4. Check invalid salary values
print("\n--- INVALID SALARY RECORDS ---")
print((df["Salary"] <= 0).sum())

# 5. Check invalid performance ratings
print("\n--- INVALID PERFORMANCE RATINGS ---")
print((~df["Performance_Rating"].between(1, 5)).sum())

# 6. Check invalid experience values
print("\n--- INVALID EXPERIENCE RECORDS ---")
print(
    (
        (df["Experience_Years"] < 0) |
        (df["Experience_Years"] > df["Age"] - 18)
    ).sum()
)

# 7. Check invalid dates
print("\n--- INVALID JOINING DATES ---")
print(df["Joining_Date"].isna().sum())

# Save cleaned dataset
cleaned_path = PROJECT_ROOT / "dataset" / "hr_employee_data_cleaned.csv"

df.to_csv(cleaned_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", cleaned_path)