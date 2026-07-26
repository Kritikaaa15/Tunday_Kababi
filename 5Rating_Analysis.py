# %%
# ======================================
# RATING ANALYSIS
# ======================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# %%
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df



# %%
# ======================================
# 1. Which Dish has Highest Rating?
# ======================================

dish_rating = df.groupby("Dish_Ordered")["Rating"].mean()

print("="*50)
print("AVERAGE RATING OF EACH DISH")
print("="*50)
print(dish_rating)

print("\nHighest Rated Dish :", dish_rating.idxmax())
print("Average Rating :", round(dish_rating.max(),2))


# %%
# ======================================
# 2. Which Branch has Highest Rating?
# ======================================

branch_rating = df.groupby("Branch")["Rating"].mean()

print("\n" + "="*50)
print("AVERAGE RATING OF EACH BRANCH")
print("="*50)
print(branch_rating)

print("\nHighest Rated Branch :", branch_rating.idxmax())
print("Average Rating :", round(branch_rating.max(),2))


# %%
# ======================================
# 3. Relationship Between Price and Rating
# ======================================

print("\n" + "="*50)
print("PRICE AND RATING")
print("="*50)

correlation = df["Price"].corr(df["Rating"])

print("Correlation between Price and Rating :", round(correlation,2))


# %%

# ======================================
# 4. Rating Distribution
# ======================================

rating_count = df["Rating"].value_counts().sort_index()

print("\n" + "="*50)
print("RATING DISTRIBUTION")
print("="*50)
print(rating_count)


# %%
# ======================================
# SCATTER PLOT
# Price vs Rating
# ======================================

plt.figure(figsize=(8,5))

plt.scatter(df["Price"],
            df["Rating"],
            color="blue")

plt.title("Relationship Between Price and Rating")
plt.xlabel("Price (₹)")
plt.ylabel("Rating")

plt.grid(True)

plt.show()

# %%
# ======================================
# BOX PLOT
# Rating Distribution
# ======================================

plt.figure(figsize=(6,5))

plt.boxplot(df["Rating"])

plt.title("Box Plot of Ratings")
plt.ylabel("Rating")

plt.show()

# %%
# ======================================
# HISTOGRAM
# Rating Distribution
# ======================================

plt.figure(figsize=(8,5))

plt.hist(df["Rating"],
         bins=5,
         color="orange",
         edgecolor="black")

plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Customers")

plt.show()

# %%


