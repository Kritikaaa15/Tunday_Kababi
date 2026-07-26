# %%
# ======================================
# WAITING TIME ANALYSIS
# ======================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt









# %%
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df


# %%
# ======================================
# 1. Average Waiting Time
# ======================================

average_waiting = np.mean(df["Waiting_Time_Min"])

print("="*50)
print("AVERAGE WAITING TIME")
print("="*50)
print("Average Waiting Time :", round(average_waiting,2), "Minutes")


# %%
# ======================================
# 2. Waiting Time vs Rating
# ======================================

print("\n" + "="*50)
print("WAITING TIME VS RATING")
print("="*50)

correlation = df["Waiting_Time_Min"].corr(df["Rating"])

print("Correlation :", round(correlation,2))


# %%
# ======================================
# 3. Waiting Time by Branch
# ======================================

branch_waiting = df.groupby("Branch")["Waiting_Time_Min"].mean()

print("\n" + "="*50)
print("AVERAGE WAITING TIME BY BRANCH")
print("="*50)
print(branch_waiting)

highest_wait = branch_waiting.idxmax()
lowest_wait = branch_waiting.idxmin()

print("\nBranch with Highest Waiting Time :", highest_wait)
print("Average Waiting Time :", round(branch_waiting.max(),2), "Minutes")

print("\nBranch with Lowest Waiting Time :", lowest_wait)
print("Average Waiting Time :", round(branch_waiting.min(),2), "Minutes")


# %%
# ======================================
# SCATTER PLOT
# Waiting Time vs Rating
# ======================================

plt.figure(figsize=(8,5))

plt.scatter(df["Waiting_Time_Min"],
            df["Rating"],
            color="blue")

plt.title("Waiting Time vs Rating")
plt.xlabel("Waiting Time (Minutes)")
plt.ylabel("Customer Rating")

plt.grid(True)

plt.show()


# %%
# ======================================
# BOX PLOT
# Waiting Time by Branch
# ======================================

branches = df["Branch"].unique()

waiting_data = []

for branch in branches:
    waiting_data.append(
        df[df["Branch"] == branch]["Waiting_Time_Min"]
    )

plt.figure(figsize=(8,5))

plt.boxplot(waiting_data, labels=branches)

plt.title("Waiting Time by Branch")
plt.xlabel("Branch")
plt.ylabel("Waiting Time (Minutes)")

plt.show()

# %%


