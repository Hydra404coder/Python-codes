import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("employee_data.csv")

df = pd.read_excel("employee_data.xlsx")

print(df.head())     # first 5 rows
print(df.tail(3))    # last 3 rows
print(df.shape)      # shows (rows, columns)

avg_salary = df["Salary"].mean()
print("Average Salary =", avg_salary)

max_salary = df["Salary"].max()
max_emp = df[df["Salary"] == max_salary]
print("Highest Salary Employee:")
print(max_emp)

min_salary = df["Salary"].min()
min_emp = df[df["Salary"] == min_salary]
print("Lowest Salary Employee:")
print(min_emp)

dept_count = df["Department"].value_counts()
print("Employees per department:")
print(dept_count)

high_salary = df[df["Salary"] > 50000]
print("Employees with salary > 50000:")
print(high_salary)

it_dept = df[df["Department"] == "IT"]
print("IT Department Employees:")
print(it_dept)

exp_more_5 = df[df["Experience"] > 5]
print("Experience > 5 Years:")
print(exp_more_5)

age_range = df[(df["Age"] >= 25) & (df["Age"] <= 35)]
print("Age between 25 and 35:")
print(age_range)
hr_high_salary = df[(df["Department"] == "HR") & (df["Salary"] > 40000)]
print("HR with salary > 40000:")
print(hr_high_salary)

sales_exp = df[(df["Department"] == "Sales") & (df["Experience"] > 3)]
print("Sales with experience > 3:")
print(sales_exp)

chennai_low = df[(df["City"] == "Chennai") & (df["Salary"] < 30000)]
print("Chennai employees with low salary:")
print(chennai_low)

sorted_salary = df.sort_values(by="Salary")
print("Salary sorted ascending:")
print(sorted_salary)
sorted_exp = df.sort_values(by="Experience", ascending=False)
print("Experience sorted descending:")
print(sorted_exp)

avg_dept_salary = df.groupby("Department")["Salary"].mean()
print("Average salary per department:")
print(avg_dept_salary)

city_count = df["City"].value_counts()
print("City wise employee count:")
print(city_count)

# -------------------------------------

# STEP 8: CREATE NEW COLUMNS

# -------------------------------------

# Salary status column (High/Low)

df["Salary Status"] = df["Salary"].apply(
lambda x: "High" if x > 50000 else "Low"
)

# Seniority based on experience

def seniority(exp):
    if exp >= 10:
        return "Senior"
    elif exp >= 5:
        return "Mid"
    else:
        return "Junior"

df["Seniority"] = df["Experience"].apply(seniority)

print(df)

# -------------------------------------

# STEP 9: CHARTS

# -------------------------------------

# Bar chart – employees per department

df["Department"].value_counts().plot(kind="bar")
plt.title("Employees per Department")
plt.xlabel("Department")
plt.ylabel("Count")
plt.show()

# Pie chart – employees per city

df["City"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Employees per City")
plt.show()

# Line chart – salary trend

df_sorted = df.sort_values("Salary")
plt.plot(df_sorted["Salary"])
plt.title("Salary Trend (Low to High)")
plt.ylabel("Salary")
plt.show()

# -------------------------------------

# STEP 10: EXPORT RESULTS

# -------------------------------------

# Save high salary employees

high_salary.to_csv("high_salary.csv", index=False)

# Save department average salary

avg_dept_salary.to_csv("dept_avg_salary.csv")


