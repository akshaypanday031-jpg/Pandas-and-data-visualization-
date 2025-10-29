import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "EmployeeID": [101, 102, 103, 104, 105, 106],
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "Finance"],
    "JoiningDate": pd.to_datetime(["2020-01-15", "2019-03-20", "2021-07-10", "2018-06-01", "2020-09-23", "2022-02-11"]),
    "Salary": [50000, 60000, 70000, 80000, 55000, 65000],
    "ExperienceYears": [3, 5, 2, 7, 4, 1],
    "Remote": [True, False, True, False, True, False]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)
print("\nHead:\n", df.head())
print("\nDescribe:\n", df.describe())
print("\nShape:", df.shape)
print("\nColumns:", df.columns)
print("\nFilter Salary > 60000:\n", df[df["Salary"] > 60000])
print("\nSort by Experience:\n", df.sort_values(by="ExperienceYears"))
print("\nAverage Salary by Department:\n", df.groupby("Department")["Salary"].mean())
df["Bonus"] = df["Salary"] * 0.1
df.rename(columns={"Salary": "BaseSalary", "ExperienceYears": "YearsExp"}, inplace=True)
df["BaseSalary"] = df["BaseSalary"].apply(lambda x: x * 1.05)
df["JoiningYear"] = df["JoiningDate"].dt.year
df["Name_upper"] = df["Name"].str.upper()
data2 = {"EmployeeID": [101, 102, 103, 108], "Project": ["P1", "P2", "P3", "P4"]}
df_projects = pd.DataFrame(data2)
merged_df = pd.merge(df, df_projects, on="EmployeeID", how="left")
pivot = df.pivot_table(values="BaseSalary", index="Department", columns="Remote", aggfunc="mean")
print("\nMerged DataFrame:\n", merged_df)
print("\nPivot Table:\n", pivot)

plt.figure(figsize=(10,8))
plt.subplot(2,2,1)
plt.bar(df["Name"], df["BaseSalary"], color="green", edgecolor="black")
plt.title("Employee Salaries")
plt.xlabel("Name")
plt.ylabel("Base Salary")

plt.subplot(2,2,2)
plt.plot(df["Name"], df["YearsExp"], marker="o", linestyle="--", color="blue")
plt.title("Experience Years")
plt.xlabel("Name")
plt.ylabel("YearsExp")
plt.grid(True)

plt.subplot(2,2,3)
plt.scatter(df["BaseSalary"], df["YearsExp"], color="red", marker="x")
plt.title("Salary vs Experience")
plt.xlabel("BaseSalary")
plt.ylabel("YearsExp")
plt.grid(True)

plt.subplot(2,2,4)
dept_counts = df["Department"].value_counts()
plt.pie(dept_counts, labels=dept_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Department Distribution")

plt.tight_layout()
plt.show()
