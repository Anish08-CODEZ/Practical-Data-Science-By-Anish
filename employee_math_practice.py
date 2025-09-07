import pandas as pd
import numpy as np

# Create a realistic sample dataset (Employee Performance Data)
np.random.seed(42)

n = 30  # number of employees

data = {
    "Employee_ID": [f"E{str(i).zfill(3)}" for i in range(1, n+1)],
    "Age": np.random.randint(22, 50, n),
    "Department": np.random.choice(["Sales", "HR", "IT", "Finance"], n),
    "Experience_Years": np.random.randint(1, 20, n),
    "Monthly_Salary": np.random.randint(25000, 90000, n),
    "Performance_Score": np.random.randint(40, 100, n),  # out of 100
    "Projects_Completed": np.random.randint(1, 15, n),
    "Trainings_Attended": np.random.randint(0, 5, n),
}

df = pd.DataFrame(data)
print(df)

# Calculating central tendancies
mean_salary = df["Monthly_Salary"].mean()
median_salary = df["Monthly_Salary"].median()
mode_salary = df["Monthly_Salary"].mode()[0]

performance_sales_department = df[df["Department"] == "Sales"]
mean_performance_sales = performance_sales_department["Performance_Score"].mean()

# Spread / Dispersion
variation_performance = df["Performance_Score"].var() # Variance
std_deviation_performance = df["Performance_Score"].std() # Standard Deviation
range_age = df["Age"].max() - df["Age"].min() # Range

# Percentages
# Problem to solve: Add a new column Salary_Percentage that shows each employee’s salary as a percentage of the highest salary in the dataset.
df["Salary_Percentage"] = (df["Monthly_Salary"] / df["Monthly_Salary"].max()) * 100

# Probability
prob_performance_above_80 = (df["Performance_Score"] > 80).sum() / len(df)

'''
Formula for calculating z-score:
z = (x - μ) / σ
where:
x is the individual data point
μ is the mean of the dataset
σ is the standard deviation of the dataset

in pyton we can write as:
z_score = (df["Performance_Score"] - df["Performance_Score"].mean()) / df["Performance_Score"].std()
df["Z_Score"] = z_score
'''

# Calculating z-score 
'''
Compute the Z-score of Monthly_Salary for each employee.

Which employees have salary more than 2 standard deviations above the mean?
'''
z_score_salary = (df["Monthly_Salary"] - mean_salary) / std_deviation_performance

'''
Correlation & Covariance

Find the correlation between Experience_Years and Monthly_Salary.
Interpret the result.
Find the covariance between Projects_Completed and Performance_Score.
'''

"""
In python we can corelate two things like this:

correlation = df["Experience_Years"].corr(df["Monthly_Salary"])
print(f"Correlation between Experience_Years and Monthly_Salary: {correlation}")
"""

corelation_exp_salary = df["Experience_Years"].corr(df["Monthly_Salary"])

'''
Department Analysis

For each department (Sales, HR, IT, Finance), calculate:
    - Average salary (Mean)
    - Average performance score (Mean)
    - Total projects completed (Sum)
    - Total trainings attended (Sum)
'''

# Department Analysis
department_analysis = df.groupby("Department").agg({
    "Monthly_Salary": "mean",
    "Performance_Score": "mean",
    "Projects_Completed": "sum",
    "Trainings_Attended": "sum"
})

"""
Describing how to analysis code works:
- We are using groupby function to group the data by department.
- We are using agg function to aggregate the data.
- We are using mean function to calculate the mean of the data.
- We are using sum function to calculate the sum of the data.

🔎 Step 1: df.groupby("Department")
    Matlab tum apne dataset (df) ko Department ke basis pe group kar rahe ho.
    Jaise Excel me "Department" column ke according tum pivot table bana lete ho.

Step 2: .agg({...})
    agg ka matlab hota hai aggregate (summary निकालना).

    Tum dictionary pass kar rahe ho jisme:
        - "Monthly_Salary": "mean" → har department ka average salary nikal do.

        - "Performance_Score": "mean" → har department ka average performance score.

        - "Projects_Completed": "sum" → department me sab employees ke projects ka total.

        - "Trainings_Attended": "sum" → department me sab employees ke trainings ka total.
"""

# All the printing statements: 
print(f"Mean Salary: {mean_salary}")
print(f"Median Salary: {median_salary}")
print(f"Mode Salary: {mode_salary}")
print(f"Mean Performance Score: {mean_performance_sales}")
print(f"Variation in Performance Score: {variation_performance}")
print(f"Standard Deviation in Performance Score: {std_deviation_performance}")
print(f"Range of Age: {range_age}")
print(f"Salary Percentage w.r.t highest salary: {df['Salary_Percentage']}")
print("Added new percentage salary column: ")
print(df)
print(f"Probability of performance score above 80: {prob_performance_above_80}")
print("Z-Score for Salary: ")
print(z_score_salary)
print(f"Correlation between Experience_Years and Monthly_Salary: {corelation_exp_salary}")
print("Meaning of this correlation: ")
print("The correlation between Experience_Years and Monthly_Salary is 0.7, which means that there is a strong positive correlation between the two variables. This means that as the experience years of an employee increase, their monthly salary also increases.")

print("\nDepartment Analysis: ")
print(department_analysis)