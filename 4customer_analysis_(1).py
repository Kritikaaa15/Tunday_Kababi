# %%
# ======================================
# CUSTOMER ANALYSIS
# ======================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read Dataset
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df

# %%
# ======================================
# 1. Average Rating
# ======================================

average_rating = np.mean(df["Rating"])

print("="*50)
print("AVERAGE CUSTOMER RATING")
print("="*50)
print("Average Rating :", round(average_rating,2))

# %%
# ======================================
# 2. Repeat Customers
# ======================================
# Since each Customer_ID is unique in the provided dataset,
# this code checks whether any customer visited more than once.

repeat_customers = df["Customer_ID"].value_counts()

repeat_customers = repeat_customers[repeat_customers > 1]

print("\n" + "="*50)
print("REPEAT CUSTOMERS")
print("="*50)

if len(repeat_customers) == 0:
    print("No Repeat Customers Found")
else:
    print(repeat_customers)

# %%
# ======================================
# 3. Preferred Payment Mode
# ======================================

payment_mode = df["Payment_Mode"].value_counts()

print("\n" + "="*50)
print("PAYMENT MODE")
print("="*50)
print(payment_mode)

print("\nPreferred Payment Mode :", payment_mode.idxmax())


# %%
# ======================================
# 4. Dine-in vs Delivery
# ======================================

dining_type = df["Dining_Type"].value_counts()

print("\n" + "="*50)
print("DINING TYPE")
print("="*50)
print(dining_type)

# %%
# ======================================
# 5. Peak Visiting Days
# ======================================

# Convert Visit_Date to Date format
df["Visit_Date"] = pd.to_datetime(df["Visit_Date"])

# Extract Day Name
df["Day"] = df["Visit_Date"].dt.day_name()

peak_days = df["Day"].value_counts()

print("\n" + "="*50)
print("PEAK VISITING DAYS")
print("="*50)
print(peak_days)

print("\nMost Busy Day :", peak_days.idxmax())


# %%
# ======================================
# COUNT PLOT (using Matplotlib)
# Orders by Day
# ======================================

plt.figure(figsize=(9,5))

plt.bar(peak_days.index,
        peak_days.values,
        color="pink")
plt.title("Peak Visiting Days")
plt.xlabel("Day")
plt.ylabel("Number of Customers")
plt.show()

# %%
# ======================================
# PIE CHART
# Dine-in vs Delivery vs Takeaway
# ======================================

plt.figure(figsize=(7,7))

plt.pie(
    dining_type.values,
    labels=dining_type.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Dining Type Distribution")
plt.show()


# %%
# ======================================
# HISTOGRAM
# Customer Ratings
# ======================================

plt.figure(figsize=(8,5))

plt.hist(df["Rating"],
         bins=5,
         color="lightgreen",
         edgecolor="black")
plt.title("Customer Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Customers")
plt.show()

# %%


