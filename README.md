# HR Analytics Dashboard

## Project Overview

The HR Analytics Dashboard is an interactive data analytics project built using Python, Pandas, Plotly, and Streamlit.

It analyzes employee information to explore workforce distribution, salary patterns, employee experience, and attrition.

The dashboard provides interactive filters and visualizations to help users explore HR data and understand workforce trends.

**Note:** This project uses a synthetic dataset created for learning and demonstration purposes.

## Key Features

- Workforce overview with KPI cards.
- Employee distribution by department.
- Average salary analysis by department.
- Employee attrition distribution.
- Department-wise attrition analysis.
- Department-wise attrition rate.
- Interactive filters for department, work mode, job role, and attrition status.
- Employee search by name or Employee ID.
- Download filtered employee records as CSV.
- Dynamic HR insights.

## Technologies Used

- Python
- Pandas
- NumPy
- Plotly Express
- Streamlit
- VS Code
- Git and GitHub

## Project Structure

```text
HR_Analysis/
│
├── dataset/
│   └── hr_employee_data.csv
│
├── notebooks/
│   └── hr_analysis.ipynb
│
├── src/
│   ├── generate_dataset.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualizations.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd HR_Analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run app.py
```

## Learning Outcomes

- Data loading and inspection using Pandas.
- Data cleaning and validation.
- Exploratory Data Analysis (EDA).
- Grouping and aggregation.
- Data visualization using Plotly.
- Interactive dashboard development using Streamlit.
- Building data filters and search functionality.
- Exporting filtered datasets to CSV.

## Future Enhancements

- Advanced employee attrition analysis.
- Employee demographics analysis.
- Salary distribution by experience and job role.
- More interactive dashboard features.
- Predictive attrition analysis using Machine Learning.

## Author

Sri Poojitha Padamati
