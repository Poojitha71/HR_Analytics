
import pandas as pd
import numpy as np

# 1. Make results reproducible
np.random.seed(42)

# 2. Number of employee records
num_employees = 500

# 3. Employee information
first_names = [
    "Rahul", "Priya", "Arjun", "Sneha", "Kiran",
    "Ananya", "Ravi", "Meena", "Aarav", "Diya",
    "Vikram", "Neha", "Rohan", "Aisha", "Varun",
    "Pooja", "Aditya", "Kavya", "Sanjay", "Isha"
]

departments = [
    "IT", "HR", "Finance", "Sales",
    "Marketing", "Operations"
]

job_roles = {
    "IT": ["Software Engineer", "Data Analyst", "Team Lead"],
    "HR": ["HR Executive", "HR Manager", "Recruiter"],
    "Finance": ["Accountant", "Financial Analyst", "Finance Manager"],
    "Sales": ["Sales Executive", "Sales Manager", "Sales Analyst"],
    "Marketing": ["Marketing Executive", "SEO Specialist", "Marketing Manager"],
    "Operations": ["Operations Executive", "Operations Manager", "Coordinator"]
}

salary_ranges = {
    "Software Engineer": (400000, 1400000),
    "Data Analyst": (350000, 1000000),
    "Team Lead": (800000, 1800000),
    "HR Executive": (250000, 600000),
    "HR Manager": (700000, 1400000),
    "Recruiter": (300000, 750000),
    "Accountant": (300000, 800000),
    "Financial Analyst": (400000, 1100000),
    "Finance Manager": (800000, 1700000),
    "Sales Executive": (250000, 700000),
    "Sales Manager": (700000, 1500000),
    "Sales Analyst": (350000, 900000),
    "Marketing Executive": (250000, 650000),
    "SEO Specialist": (300000, 800000),
    "Marketing Manager": (750000, 1500000),
    "Operations Executive": (250000, 650000),
    "Operations Manager": (700000, 1400000),
    "Coordinator": (250000, 600000)
}

# 4. Generate employee details
names = np.random.choice(first_names, num_employees)

ages = np.random.randint(21, 61, num_employees)

genders = np.random.choice(
    ["Male", "Female", "Other"],
    num_employees,
    p=[0.48, 0.48, 0.04]
)

employee_departments = np.random.choice(
    departments,
    num_employees
)

job_role_list = [
    np.random.choice(job_roles[department])
    for department in employee_departments
]

# 5. Generate experience
experience = [
    np.random.randint(0, min(age - 18, 36))
    for age in ages
]

# 6. Generate salary based on job role and experience
salaries = []

for role, years in zip(job_role_list, experience):
    minimum, maximum = salary_ranges[role]

    salary = minimum + (
        (maximum - minimum) * years / 20
    )

    salary += np.random.normal(0, 30000)

    salary = int(np.clip(salary, minimum, maximum))
    salaries.append(salary)

# 7. Generate joining dates
joining_dates = pd.to_datetime(
    np.random.choice(
        pd.date_range("2015-01-01", "2026-12-01"),
        num_employees
    )
)

# 8. Other employee information
education = np.random.choice(
    ["Bachelor's", "Master's", "PhD", "Diploma"],
    num_employees,
    p=[0.50, 0.30, 0.05, 0.15]
)

performance = np.random.choice(
    [1, 2, 3, 4, 5],
    num_employees,
    p=[0.05, 0.10, 0.45, 0.30, 0.10]
)

work_mode = np.random.choice(
    ["Office", "Remote", "Hybrid"],
    num_employees,
    p=[0.40, 0.25, 0.35]
)

attrition = np.random.choice(
    ["Yes", "No"],
    num_employees,
    p=[0.15, 0.85]
)

# 9. Create the DataFrame
df = pd.DataFrame({
    "Employee_ID": [
        f"EMP{i:04d}" for i in range(1, num_employees + 1)
    ],
    "Name": names,
    "Age": ages,
    "Gender": genders,
    "Department": employee_departments,
    "Job_Role": job_role_list,
    "Salary": salaries,
    "Joining_Date": joining_dates,
    "Experience_Years": experience,
    "Education": education,
    "Performance_Rating": performance,
    "Work_Mode": work_mode,
    "Attrition": attrition
})

# 10. Save the dataset
output_path = "dataset/hr_employee_data.csv"

df.to_csv(output_path, index=False)

print("HR Employee Dataset created successfully!")
print("Dataset shape:", df.shape)
print("\nFirst five records:")
print(df.head())
