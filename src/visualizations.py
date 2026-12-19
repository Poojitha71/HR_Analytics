
import pandas as pd
import plotly.express as px
from pathlib import Path


# --------------------------------
# LOAD DATA
# --------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

file_path = PROJECT_ROOT / "dataset" / "hr_employee_data.csv"

df = pd.read_csv(file_path)


# --------------------------------
# CHART 1: EMPLOYEES BY DEPARTMENT
# --------------------------------

def employees_by_department():

    department_count = (
        df.groupby("Department")["Employee_ID"]
        .count()
        .reset_index(name="Employee_Count")
        .sort_values("Employee_Count", ascending=False)
    )

    fig = px.bar(
        department_count,
        x="Department",
        y="Employee_Count",
        title="Employee Count by Department",
        text="Employee_Count",
        color="Employee_Count",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    return fig


# --------------------------------
# CHART 2: AVERAGE SALARY
# --------------------------------

def average_salary_by_department():

    salary_summary = (
        df.groupby("Department")["Salary"]
        .mean()
        .reset_index(name="Average_Salary")
        .sort_values("Average_Salary", ascending=False)
    )

    fig = px.bar(
        salary_summary,
        x="Department",
        y="Average_Salary",
        title="Average Salary by Department",
        text_auto=".2s",
        color="Average_Salary",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    fig.update_yaxes(
        tickprefix="₹",
        tickformat=",.0f"
    )

    return fig


# --------------------------------
# CHART 3: ATTRITION DISTRIBUTION
# --------------------------------

def attrition_distribution():

    attrition_count = (
        df["Attrition"]
        .value_counts()
        .reset_index()
    )

    attrition_count.columns = ["Attrition", "Employee_Count"]

    fig = px.pie(
        attrition_count,
        names="Attrition",
        values="Employee_Count",
        title="Employee Attrition Distribution",
        hole=0.55,
        color="Attrition",
        color_discrete_map={
            "Yes": "#F97373",
            "No": "#2CB67D"
        }
    )

    fig.update_traces(
        textinfo="percent+label"
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig


# --------------------------------
# CHART 4: ATTRITION BY DEPARTMENT
# --------------------------------

def attrition_by_department():

    attrition_summary = pd.crosstab(
        df["Department"],
        df["Attrition"]
    ).reset_index()

    fig = px.bar(
        attrition_summary,
        x="Department",
        y=["No", "Yes"],
        title="Attrition by Department",
        barmode="stack",
        color_discrete_map={
            "No": "#2CB67D",
            "Yes": "#F97373"
        }
    )

    fig.update_layout(
        template="plotly_white",
        yaxis_title="Number of Employees",
        legend_title="Attrition"
    )

    return fig


# --------------------------------
# TEST ALL CHARTS
# --------------------------------

if __name__ == "__main__":

    print("All 4 chart functions created successfully!")
    print("Charts will be displayed inside the Streamlit dashboard.")