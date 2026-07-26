
# ============================================
# EXPLORATORY DATA ANALYSIS (EDA)
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")

# ============================================
# 1. Dataset Overview
# ============================================

print("="*60)
print("DATASET OVERVIEW")
print("="*60)

print("\nFirst 5 Records")
print(df.head())

print("\nLast 5 Records")
print(df.tail())

print("\nDataset Shape")
print(df.shape)

print("\nNumber of Rows :", df.shape[0])
print("Number of Columns :", df.shape[1])

print("\nColumn Names")
print(df.columns.tolist())

# ============================================
# 2. Dataset Information
# ============================================

print("\n" + "="*60)
print("DATASET INFORMATION")
print("="*60)

print(df.info())

# ============================================
# 3. Missing Values
# ============================================

print("\n" + "="*60)
print("MISSING VALUES")
print("="*60)

print(df.isnull().sum())

# ============================================
# 4. Duplicate Records
# ============================================

print("\n" + "="*60)
print("DUPLICATE RECORDS")
print("="*60)

duplicates = df.duplicated().sum()

print("Duplicate Records :", duplicates)

# ============================================
# 5. Statistical Summary
# ============================================

print("\n" + "="*60)
print("STATISTICAL SUMMARY")
print("="*60)

print(df.describe())

# ============================================
# 6. Unique Values
# ============================================

print("\n" + "="*60)
print("UNIQUE VALUES")
print("="*60)

print("Branches :", df["Branch"].unique())
print("Categories :", df["Category"].unique())
print("Dining Types :", df["Dining_Type"].unique())
print("Payment Modes :", df["Payment_Mode"].unique())

# ============================================
# 7. Correlation
# ============================================

print("\n" + "="*60)
print("CORRELATION MATRIX")
print("="*60)

correlation = df[["Price","Quantity","Total_Bill","Rating","Waiting_Time_Min"]].corr()

print(correlation)

# ============================================
# 8. Revenue Overview
# ============================================

print("\n" + "="*60)
print("REVENUE OVERVIEW")
print("="*60)

print("Total Revenue : ₹", np.sum(df["Total_Bill"]))
print("Average Revenue : ₹", round(np.mean(df["Total_Bill"]),2))

# ============================================
# 9. Rating Overview
# ============================================

print("\n" + "="*60)
print("RATING OVERVIEW")
print("="*60)

print("Average Rating :", round(np.mean(df["Rating"]),2))
print("Highest Rating :", np.max(df["Rating"]))
print("Lowest Rating :", np.min(df["Rating"]))

# ============================================
# 10. Waiting Time Overview
# ============================================

print("\n" + "="*60)
print("WAITING TIME OVERVIEW")
print("="*60)

print("Average Waiting Time :", round(np.mean(df["Waiting_Time_Min"]),2))
print("Maximum Waiting Time :", np.max(df["Waiting_Time_Min"]))
print("Minimum Waiting Time :", np.min(df["Waiting_Time_Min"]))

# ============================================
# VISUALIZATION 1
# Rating Distribution
# ============================================

plt.figure(figsize=(8,5))

plt.hist(df["Rating"],
         bins=5,
         edgecolor="black")

plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")

plt.show()

# ============================================
# VISUALIZATION 2
# Price Distribution
# ============================================

plt.figure(figsize=(8,5))

plt.hist(df["Price"],
         bins=8,
         edgecolor="black")

plt.title("Price Distribution")
plt.xlabel("Price (₹)")
plt.ylabel("Frequency")

plt.show()

# ============================================
# VISUALIZATION 3
# Branch Distribution
# ============================================

branch_count = df["Branch"].value_counts()

plt.figure(figsize=(7,5))

plt.bar(branch_count.index,
        branch_count.values)

plt.title("Orders by Branch")
plt.xlabel("Branch")
plt.ylabel("Orders")

plt.show()

# ============================================
# VISUALIZATION 4
# Payment Mode
# ============================================

payment = df["Payment_Mode"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(payment.values,
        labels=payment.index,
        autopct="%1.1f%%",
        startangle=90)

plt.title("Payment Mode Distribution")

plt.show()

# ============================================
# VISUALIZATION 5
# Dining Type
# ============================================

dining = df["Dining_Type"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(dining.values,
        labels=dining.index,
        autopct="%1.1f%%",
        startangle=90)

plt.title("Dining Type Distribution")

plt.show()

# ============================================
# VISUALIZATION 6
# Waiting Time vs Rating
# ============================================

plt.figure(figsize=(8,5))

plt.scatter(df["Waiting_Time_Min"],
            df["Rating"])

plt.title("Waiting Time vs Rating")
plt.xlabel("Waiting Time (Minutes)")
plt.ylabel("Rating")

plt.grid(True)

plt.show()

# ============================================
# VISUALIZATION 7
# Total Bill Box Plot
# ============================================

plt.figure(figsize=(6,5))

plt.boxplot(df["Total_Bill"])

plt.title("Box Plot of Total Bill")
plt.ylabel("Total Bill (₹)")

plt.show()


# %%


