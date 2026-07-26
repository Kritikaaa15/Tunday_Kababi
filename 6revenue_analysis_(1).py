# %%
# ======================================
# REVENUE ANALYSIS
# ======================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read Dataset
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df

# %%
# ======================================
# 1. Revenue by Branch
# ======================================

branch_revenue = df.groupby("Branch")["Total_Bill"].sum()

print("="*50)
print("REVENUE BY BRANCH")
print("="*50)
print(branch_revenue)

# %%
# ======================================
# 2. Revenue by Dish
# ======================================

dish_revenue = df.groupby("Dish_Ordered")["Total_Bill"].sum()

print("\n" + "="*50)
print("REVENUE BY DISH")
print("="*50)
print(dish_revenue)


# %%
# ======================================
# 3. Revenue by Month
# ======================================

# Convert Visit_Date into Date Format
df["Visit_Date"] = pd.to_datetime(df["Visit_Date"])

# Extract Month Name
df["Month"] = df["Visit_Date"].dt.strftime("%b")

# Arrange Months in Correct Order
month_order = ["Jan","Feb","Mar","Apr","May","Jun",
               "Jul","Aug","Sep","Oct","Nov","Dec"]

monthly_revenue = df.groupby("Month")["Total_Bill"].sum()
monthly_revenue = monthly_revenue.reindex(month_order)

print("\n" + "="*50)
print("REVENUE BY MONTH")
print("="*50)
print(monthly_revenue)


# %%
# ======================================
# 4. Revenue by Category
# ======================================

category_revenue = df.groupby("Category")["Total_Bill"].sum()

print("\n" + "="*50)
print("REVENUE BY CATEGORY")
print("="*50)
print(category_revenue)

# %%
# ======================================
# STACKED BAR CHART
# Revenue by Branch and Category
# ======================================

stacked_data = df.pivot_table(
    values="Total_Bill",
    index="Branch",
    columns="Category",
    aggfunc="sum"
)

stacked_data.plot(
    kind="bar",
    stacked=True,
    figsize=(9,6)
)

plt.title("Revenue by Branch and Category")
plt.xlabel("Branch")
plt.ylabel("Revenue (₹)")
plt.legend(title="Category")
plt.show()

# %%
# ======================================
# AREA CHART
# Monthly Revenue Trend
# ======================================

plt.figure(figsize=(10,5))

plt.fill_between(
    monthly_revenue.index,
    monthly_revenue.values,
    color="skyblue",
    alpha=0.6
)

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="blue"
)

plt.title("Monthly Revenue ")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.grid(True)
plt.show()

# %%


