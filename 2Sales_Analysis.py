# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# %%
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df

# %%
# ======================================
# 1. Total Revenue
# ======================================

total_revenue = np.sum(df["Total_Bill"])

print("="*50)
print("TOTAL REVENUE")
print("="*50)
print("₹", total_revenue)


# %%
# ======================================
# 2. Average Order Value
# ======================================

average_order = np.mean(df["Total_Bill"])

print("\n" + "="*50)
print("AVERAGE ORDER VALUE")
print("="*50)
print("₹", round(average_order,2))


# %%
# ======================================
# 3. Highest Revenue Dish
# ======================================

dish_revenue = df.groupby("Dish_Ordered")["Total_Bill"].sum()

print("\n" + "="*50)
print("REVENUE BY DISH")
print("="*50)
print(dish_revenue)

highest_revenue_dish = dish_revenue.idxmax()
highest_revenue = dish_revenue.max()

print("\nHighest Revenue Dish :", highest_revenue_dish)
print("Revenue : ₹", highest_revenue)

# %%
# ======================================
# 4. Lowest Revenue Dish
# ======================================

lowest_revenue_dish = dish_revenue.idxmin()
lowest_revenue = dish_revenue.min()

print("\nLowest Revenue Dish :", lowest_revenue_dish)
print("Revenue : ₹", lowest_revenue)


# %%
# ======================================
# 5. Monthly Sales Trend
# ======================================

# Convert Visit_Date to Date format
df["Visit_Date"] = pd.to_datetime(df["Visit_Date"])

# Extract Month Name
df["Month"] = df["Visit_Date"].dt.strftime("%b")

# Arrange months in correct order
month_order = ["Jan","Feb","Mar","Apr","May","Jun",
               "Jul","Aug","Sep","Oct","Nov","Dec"]

monthly_sales = df.groupby("Month")["Total_Bill"].sum()
monthly_sales = monthly_sales.reindex(month_order)

print("\n" + "="*50)
print("MONTHLY SALES")
print("="*50)
print(monthly_sales)

# %%
# ======================================
# BAR GRAPH
# Revenue by Dish
# ======================================

plt.figure(figsize=(10,5))

plt.bar(dish_revenue.index,
        dish_revenue.values,
        color="skyblue")

plt.title("Revenue by Dish")
plt.xlabel("Dish")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.show()

# %%
# ======================================
# LINE PLOT
# Monthly Sales Trend
# ======================================

plt.figure(figsize=(10,5))

plt.plot(monthly_sales.index,
         monthly_sales.values,
         marker='o',
         linewidth=2,
         color="green")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.grid(True)
plt.show()

# %%


