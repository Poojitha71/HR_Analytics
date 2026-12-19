
import pandas as pd
from pathlib import Path

# --------------------------------
# 1. LOAD THE DATASET
# --------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

file_path = PROJECT_ROOT / "dataset" / "hr_employee_data.csv"

df = pd.read_csv(file_path)

df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"],
    errors="coerce"
)


# --------------------------------
# 2. EMPLOYEE COUNT BY DEPARTMENT
# --------------------------------

print("\n--- EMPLOYEE COUNT BY DEPARTMENT ---")

department_count = (
    df.groupby("Department")["Employee_ID"]
    .count()
    .sort_values(ascending=False)
)

print(department_count)


# --------------------------------
# 3. DEPARTMENT-WISE SUMMARY
# --------------------------------

print("\n--- DEPARTMENT-WISE SUMMARY ---")

department_summary = df.groupby("Department").agg(
    Employee_Count=("Employee_ID", "count"),
    Average_Salary=("Salary", "mean"),
    Average_Experience=("Experience_Years", "mean"),
    Average_Performance=("Performance_Rating", "mean")
).round(2)

department_summary = department_summary.sort_values(
    "Employee_Count",
    ascending=False
)

print(department_summary)


# --------------------------------
# 4. EMPLOYEE COUNT BY JOB ROLE
# --------------------------------

print("\n--- EMPLOYEE COUNT BY JOB ROLE ---")

job_role_count = df["Job_Role"].value_counts()

print(job_role_count)


# --------------------------------
# 5. ATTRITION ANALYSIS
# --------------------------------

print("\n--- ATTRITION COUNT ---")

attrition_count = df["Attrition"].value_counts()

print(attrition_count)


# --------------------------------
# 6. OVERALL ATTRITION RATE
# --------------------------------

print("\n--- OVERALL ATTRITION RATE ---")

attrition_rate = (
    df["Attrition"].eq("Yes").mean() * 100
)

print(f"Attrition Rate: {attrition_rate:.2f}%")


# --------------------------------
# 7. ATTRITION BY DEPARTMENT
# --------------------------------

print("\n--- ATTRITION BY DEPARTMENT ---")

attrition_summary = pd.crosstab(
    df["Department"],
    df["Attrition"]
)

print(attrition_summary)
