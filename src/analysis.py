#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment: HR Analysis
# ## 1. NumPy marks analysis

# 

# In[1]:


import numpy as np

# 4 students x 3 subjects
marks = np.array([[78, 85, 90],
                  [65, 70, 60],
                  [88, 92, 95],
                  [55, 68, 72]])

print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1).round(2))
print("Subject averages:", marks.mean(axis=0).round(2))

# Broadcasting: 5 is added to every element
print("With grace marks:\n", marks + 5)

weights = np.array([0.4, 0.3, 0.3])
print("Weighted scores:", np.dot(marks, weights).round(2))


# ## 2. Pandas exploration

# In[2]:


import pandas as pd

df = pd.read_csv("../data/employees.csv")
df.info()
display(df.describe())

print(df.loc[0, ["name", "salary"]])   # select by label
display(df.iloc[0:3, 1:4])             # select by position
display(df[(df["city"] == "Chennai") & (df["salary"] > 50000)])  # filtering


# ## 3. Data cleaning

# In[3]:


# Make a messy copy: 2 missing salaries and 1 duplicate row
dirty = pd.read_csv("../data/employees.csv")
dirty.loc[[5, 7], "salary"] = np.nan
dirty = pd.concat([dirty, dirty.iloc[[0]]], ignore_index=True)
dirty.to_csv("../data/employees_dirty.csv", index=False)

clean = pd.read_csv("../data/employees_dirty.csv")
print("Before:", clean.shape, "| Missing:", clean["salary"].isna().sum())

clean = clean.drop_duplicates()
clean["salary"] = clean["salary"].fillna(clean["salary"].median()).astype(int)

print("After:", clean.shape, "| Missing:", clean["salary"].isna().sum())
display(clean)


# ## 4. Groupby and merge

# In[4]:


departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Ravi", "Lakshmi", "Vijay", "Deepa", "Kumar"],
    "budget": [200000, 150000, 400000, 250000, 100000]
})
departments.to_csv("../data/departments.csv", index=False)
departments = pd.read_csv("../data/departments.csv")

summary = clean.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
).reset_index()
display(summary)

inner = pd.merge(clean, departments, on="department", how="inner")
left = pd.merge(clean, departments, on="department", how="left")
outer = pd.merge(clean, departments, on="department", how="outer", indicator=True)

print("Rows - inner:", len(inner), "left:", len(left), "outer:", len(outer))
display(outer)
print("No employees:", outer.loc[outer["_merge"] == "right_only", "department"].tolist())


# ## 5. Charts

# In[5]:


import matplotlib.pyplot as plt

avg = df.groupby("department")["salary"].mean()
plt.bar(avg.index, avg.values, label="Average salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
plt.savefig("../reports/bar.png", bbox_inches="tight")
plt.show()
print("Insight: Finance has the highest average salary (90,000) and Sales the lowest (41,000).")


# In[6]:


plt.hist(df["salary"], bins=5, edgecolor="black", label="Employees")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of employees")
plt.legend()
plt.savefig("../reports/histogram.png", bbox_inches="tight")
plt.show()
print("Insight: The most common band is 42,000 to 54,000, with 3 employees.")


# In[7]:


for city, group in df.groupby("city"):
    plt.scatter(group["id"], group["salary"], label=city)
plt.title("Salary by Employee ID and City")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("../reports/scatter.png", bbox_inches="tight")
plt.show()
print("Insight: Mumbai has both the highest salary (90,000) and a mid-range one (48,000).")


# In[8]:


ordered = df.sort_values("salary")
plt.plot(ordered["name"], ordered["salary"], marker="o", label="Salary")
plt.title("Salaries from Lowest to Highest")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.legend()
plt.savefig("../reports/line.png", bbox_inches="tight")
plt.show()
print("Insight: The highest salary is three times the lowest.")


# In[9]:


get_ipython().run_line_magic('timeit', 'df.groupby("department")["salary"].mean()')


# In[ ]:




