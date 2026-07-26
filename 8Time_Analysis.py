# %%
# ======================================
# TIME ANALYSIS
# ======================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# %%
df = pd.read_csv(r"C:\Users\kritika\Desktop\Project\tundey_kababi_dataset.csv")
df

# %%
# ======================================
# Convert Visit_Date to Date Format
# ======================================

df["Visit_Date"] = pd.to_datetime(df["Visit_Date"])

# %%
# Extract Month and Day Name
df["Month"] = df["Visit_Date"].dt.month_name()
df["Day"] = df["Visit_Date"].dt.day_name()


# %%
# ======================================
# Peak Month
# ======================================

month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]

month_sales = df.groupby("Month")["Total_Bill"].sum()
month_sales = month_sales.reindex(month_order)
print("="*50)
print("MONTHLY REVENUE")
print("="*50)
print(month_sales)

print("\nPeak Month :", month_sales.idxmax())
print("Revenue : ₹", month_sales.max())


# %%
# ======================================
# Peak Day
# ======================================

day_order = ["Monday","Tuesday","Wednesday","Thursday",
             "Friday","Saturday","Sunday"]

day_sales = df.groupby("Day")["Total_Bill"].sum()
day_sales = day_sales.reindex(day_order)

print("\n" + "="*50)
print("DAILY REVENUE")
print("="*50)
print(day_sales)

print("\nPeak Day :", day_sales.idxmax())
print("Revenue : ₹", day_sales.max())

# %%
# ======================================
# Peak Hour
# ======================================

print("\n" + "="*50)
print("PEAK HOUR")
print("="*50)
print("Visit_Time column is not available in the dataset.")
print("Peak Hour analysis cannot be performed.")


# %%
# ======================================
# LINE CHART
# Monthly Revenue
# ======================================

plt.figure(figsize=(10,5))

plt.plot(month_sales.index,
         month_sales.values,
         marker='o',
         linewidth=2)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()


# %%
# ======================================
# CALENDAR-STYLE HEATMAP
# Day vs Month Revenue
# ======================================

heatmap_data = df.pivot_table(
    values="Total_Bill",
    index="Day",
    columns="Month",
    aggfunc="sum",
    fill_value=0
)

heatmap_data = heatmap_data.reindex(index=day_order, columns=month_order)

plt.figure(figsize=(12,5))

plt.imshow(heatmap_data, aspect="auto")

plt.colorbar(label="Revenue (₹)")

plt.xticks(
    np.arange(len(month_order)),
    month_order,
    rotation=45
)

plt.yticks(
    np.arange(len(day_order)),
    day_order
)

plt.title("Calendar-style Revenue Heatmap")
plt.xlabel("Month")
plt.ylabel("Day")
plt.show()

# %%
import sweetviz as sv
report= sv.analyze(df)
report.show_html("Sweetviz_Report.html")


# %%


