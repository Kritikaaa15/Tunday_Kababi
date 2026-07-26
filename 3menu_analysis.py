# %%
# ================================
# MENU ANALYSIS
# ================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# %%
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df

# %%
# ------------------------------------
# 1. Most Ordered Dish
# ------------------------------------
most_ordered = df.groupby("Dish_Ordered")["Quantity"].sum()

print("\n===== MOST ORDERED DISH =====")
print(most_ordered.sort_values(ascending=False))
print("\nMost Ordered Dish :", most_ordered.idxmax())
print("Quantity Sold :", most_ordered.max())

# %%
# ------------------------------------
# 2. Least Ordered Dish
# ------------------------------------
print("\n===== LEAST ORDERED DISH =====")
print(most_ordered.sort_values())

print("\nLeast Ordered Dish :", most_ordered.idxmin())
print("Quantity Sold :", most_ordered.min())


# %%
# ------------------------------------
# 3. Average Price per Category
# ------------------------------------
average_price = df.groupby("Category")["Price"].mean()

print("\n========== AVERAGE PRICE PER CATEGORY ==========")
print(average_price)


# %%
# ------------------------------------
# 4. Category-wise Revenue
# ------------------------------------
category_revenue = df.groupby("Category")["Total_Bill"].sum()

print("\n========== CATEGORY-WISE REVENUE ==========")
print(category_revenue)


# %%
# ===================================================
# PIE CHART : Category-wise Revenue
# ===================================================

plt.figure(figsize=(7,7))

plt.pie(
    category_revenue,
    labels=category_revenue.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Revenue")
plt.show()


# %%
# ===================================================
# HORIZONTAL BAR CHART : Most Ordered Dishes
# ===================================================

dish_quantity = df.groupby("Dish_Ordered")["Quantity"].sum()
dish_quantity = dish_quantity.sort_values()

plt.figure(figsize=(10,5))

plt.barh(
    dish_quantity.index,
    dish_quantity.values
)

plt.xlabel("Quantity Sold")
plt.ylabel("Dish")
plt.title("Most Ordered Dishes")

plt.show()

# %%


