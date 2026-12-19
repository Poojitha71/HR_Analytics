
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="👥",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = PROJECT_ROOT / "dataset" / "hr_employee_data.csv"


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    data["Joining_Date"] = pd.to_datetime(
        data["Joining_Date"],
        errors="coerce"
    )

    return data


df = load_data()

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1 {
    color: #142B4A;
    font-weight: 750;
    letter-spacing: -1px;
}

h2, h3 {
    color: #203B5C;
    font-weight: 650;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E5EAF2;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(20, 40, 80, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: #142B4A;
    font-size: 27px;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5EAF2;
}

[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E5EAF2;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("👥 HR Analytics Dashboard")

st.caption(
    "Employee insights | Workforce distribution | "
    "Salary analysis | Attrition overview"
)

st.divider()

# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

departments = sorted(df["Department"].unique())

selected_departments = st.sidebar.multiselect(
    "Select Department",
    departments,
    default=departments
)

work_modes = sorted(df["Work_Mode"].unique())

selected_work_modes = st.sidebar.multiselect(
    "Select Work Mode",
    work_modes,
    default=work_modes
)

job_roles = st.sidebar.multiselect(
    "Select Job Role",
    options=sorted(df["Job_Role"].unique()),
    default=sorted(df["Job_Role"].unique())
)

attrition_status = st.sidebar.multiselect(
    "Select Attrition Status",
    options=sorted(df["Attrition"].unique()),
    default=sorted(df["Attrition"].unique())
)

employee_search = st.sidebar.text_input(
    "Search Employee",
    placeholder="Enter name or Employee ID"
)

# ==========================================
# FILTER DATA
# ==========================================

filtered_df = df[
    (df["Department"].isin(selected_departments)) &
    (df["Work_Mode"].isin(selected_work_modes)) &
    (df["Job_Role"].isin(job_roles)) &
    (df["Attrition"].isin(attrition_status))
].copy()

if employee_search:
    search_term = employee_search.strip().lower()

    filtered_df = filtered_df[
        filtered_df["Name"].str.lower().str.contains(
            search_term, na=False
        ) |
        filtered_df["Employee_ID"].str.lower().str.contains(
            search_term, na=False
        )
    ]

# ==========================================
# KPI CALCULATIONS
# ==========================================

total_employees = len(filtered_df)

average_salary = (
    filtered_df["Salary"].mean()
    if total_employees > 0 else 0
)

average_experience = (
    filtered_df["Experience_Years"].mean()
    if total_employees > 0 else 0
)

attrition_rate = (
    filtered_df["Attrition"].eq("Yes").mean() * 100
    if total_employees > 0 else 0
)

# ==========================================
# KPI CARDS
# ==========================================

st.subheader("Workforce Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Employees",
    f"{total_employees:,}"
)

col2.metric(
    "Average Salary",
    f"₹{average_salary:,.0f}"
)

col3.metric(
    "Attrition Rate",
    f"{attrition_rate:.2f}%"
)

col4.metric(
    "Average Experience",
    f"{average_experience:.1f} years"
)

st.divider()

# ==========================================
# HR INSIGHTS AND ANALYSIS
# ==========================================

if total_employees > 0:

    # ======================================
    # HR INSIGHTS
    # ======================================

    st.subheader("HR Insights")

    # Department with highest employee count

    department_counts = filtered_df["Department"].value_counts()

    top_department = department_counts.idxmax()
    top_department_count = department_counts.max()

    # Department with highest attrition rate

    attrition_by_dept = (
        filtered_df.groupby("Department")
        .agg(
            Total_Employees=("Employee_ID", "count"),
            Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
        )
    )

    attrition_by_dept["Attrition_Rate"] = (
        attrition_by_dept["Employees_Left"]
        / attrition_by_dept["Total_Employees"]
        * 100
    )

    highest_attrition_dept = (
        attrition_by_dept["Attrition_Rate"].idxmax()
    )

    highest_attrition_rate = (
        attrition_by_dept["Attrition_Rate"].max()
    )

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:
        st.info(
            f"**Largest Department:** {top_department} "
            f"({top_department_count} employees)"
        )

    with insight_col2:
        st.warning(
            f"**Highest Attrition Rate:** {highest_attrition_dept} "
            f"({highest_attrition_rate:.2f}%)"
        )

    st.divider()

    # ======================================
    # CHART 1 AND CHART 2
    # ======================================

    st.subheader("Department Analysis")

    col1, col2 = st.columns(2)

    # CHART 1: EMPLOYEE COUNT

    department_count = (
        filtered_df.groupby("Department")["Employee_ID"]
        .count()
        .reset_index(name="Employee_Count")
        .sort_values("Employee_Count", ascending=False)
    )

    fig1 = px.bar(
        department_count,
        x="Department",
        y="Employee_Count",
        text="Employee_Count",
        color="Employee_Count",
        color_continuous_scale="Blues",
        title="Employees by Department"
    )

    fig1.update_layout(
        template="plotly_white",
        showlegend=False
    )

    col1.plotly_chart(
        fig1,
        use_container_width=True,
        key="employee_department_chart"
    )

    # CHART 2: AVERAGE SALARY

    salary_summary = (
        filtered_df.groupby("Department")["Salary"]
        .mean()
        .reset_index(name="Average_Salary")
    )

    fig2 = px.bar(
        salary_summary,
        x="Department",
        y="Average_Salary",
        text_auto=".2s",
        color="Average_Salary",
        color_continuous_scale="Teal",
        title="Average Salary by Department"
    )

    fig2.update_layout(
        template="plotly_white",
        showlegend=False
    )

    fig2.update_yaxes(
        tickprefix="₹",
        tickformat=",.0f"
    )

    col2.plotly_chart(
        fig2,
        use_container_width=True,
        key="average_salary_chart"
    )

    # ======================================
    # CHART 3 AND CHART 4
    # ======================================

    st.subheader("Employee Attrition")

    col3, col4 = st.columns(2)

    # CHART 3: ATTRITION DISTRIBUTION

    attrition_count = (
        filtered_df["Attrition"]
        .value_counts()
        .reset_index()
    )

    attrition_count.columns = [
        "Attrition",
        "Employee_Count"
    ]

    fig3 = px.pie(
        attrition_count,
        names="Attrition",
        values="Employee_Count",
        hole=0.55,
        color="Attrition",
        color_discrete_map={
            "Yes": "#F97373",
            "No": "#2CB67D"
        },
        title="Attrition Distribution"
    )

    fig3.update_traces(
        textinfo="percent+label"
    )

    fig3.update_layout(
        template="plotly_white"
    )

    col3.plotly_chart(
        fig3,
        use_container_width=True,
        key="attrition_distribution_chart"
    )

    # CHART 4: ATTRITION BY DEPARTMENT

    attrition_summary = pd.crosstab(
        filtered_df["Department"],
        filtered_df["Attrition"]
    ).reindex(
        columns=["No", "Yes"],
        fill_value=0
    ).reset_index()

    fig4 = px.bar(
        attrition_summary,
        x="Department",
        y=["No", "Yes"],
        barmode="stack",
        color_discrete_map={
            "No": "#2CB67D",
            "Yes": "#F97373"
        },
        title="Attrition by Department"
    )

    fig4.update_layout(
        template="plotly_white",
        yaxis_title="Employees",
        legend_title="Attrition"
    )

    col4.plotly_chart(
        fig4,
        use_container_width=True,
        key="attrition_department_chart"
    )

    # ======================================
    # CHART 5: DEPARTMENT-WISE ATTRITION RATE
    # ======================================

    st.subheader("Department-wise Attrition Rate")

    attrition_rate_summary = (
        filtered_df.groupby("Department")
        .agg(
            Total_Employees=("Employee_ID", "count"),
            Employees_Left=(
                "Attrition",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    attrition_rate_summary["Attrition_Rate"] = (
        attrition_rate_summary["Employees_Left"]
        / attrition_rate_summary["Total_Employees"]
        * 100
    )

    attrition_rate_summary = attrition_rate_summary.sort_values(
        "Attrition_Rate",
        ascending=False
    )

    fig5 = px.bar(
        attrition_rate_summary,
        x="Department",
        y="Attrition_Rate",
        text=(
            attrition_rate_summary["Attrition_Rate"]
            .round(2).astype(str) + "%"
        ),
        color="Attrition_Rate",
        color_continuous_scale="Reds",
        title="Attrition Percentage by Department",
        hover_data=[
            "Total_Employees",
            "Employees_Left"
        ]
    )

    fig5.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Attrition Rate (%)"
    )

    fig5.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True,
        key="department_attrition_rate_chart"
    )

    st.divider()

    # ======================================
    # EMPLOYEE RECORDS
    # ======================================

    st.subheader("Employee Records")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    # ======================================
    # CSV DOWNLOAD
    # ======================================

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Employee Data",
        data=csv_data,
        file_name="filtered_employee_data.csv",
        mime="text/csv"
    )

else:

    st.warning(
        "No employees found. Please adjust your filters."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "HR Analytics Dashboard | Built with Python, "
    "Pandas, Plotly and Streamlit | Synthetic practice dataset"
)
