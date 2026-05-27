import pandas as pd
import matplotlib.pyplot as plt

# Load datasets

skills = pd.read_csv(
    "dataset/skills_dataset.csv"
)

salary = pd.read_csv(
    "dataset/salary_dataset.csv"
)

market = pd.read_csv(
    "dataset/market_trends.csv"
)


# ==========================
# Skill Demand Visualization
# ==========================

plt.figure(figsize=(8,5))

plt.bar(
    skills['Skill'],
    skills['Demand_Score']
)

plt.title(
"Skill Demand Scores"
)

plt.xlabel(
"Skills"
)

plt.ylabel(
"Demand Score"
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
"static/images/skill_demand.png"
)

plt.show()



# ==========================
# Salary Comparison
# ==========================

plt.figure(figsize=(8,5))

plt.bar(
salary['Role'],
salary['Avg_Salary_INR_LPA']
)

plt.title(
"Average Salary"
)

plt.xlabel(
"Job Roles"
)

plt.ylabel(
"Salary (LPA)"
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
"static/images/salary_chart.png"
)

plt.show()



# ==========================
# Market Growth Trends
# ==========================

plt.figure(figsize=(8,5))

plt.plot(
market['Skill'],
market['Growth_2026_Percent'],
marker='o'
)

plt.title(
"Future Growth Trends"
)

plt.xlabel(
"Skills"
)

plt.ylabel(
"Growth %"
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
"static/images/market_growth.png"
)

plt.show()



# ==========================
# Demand Distribution Pie
# ==========================

plt.figure(figsize=(7,7))

plt.pie(
skills['Demand_Score'],
labels=skills['Skill'],
autopct='%1.1f%%'
)

plt.title(
"Skill Demand Distribution"
)

plt.savefig(
"static/images/demand_pie.png"
)

plt.show()



print(
"Visualizations Generated"
)