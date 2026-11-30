
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# File paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
FIGURES_DIR = BASE_DIR / "figures"

FIGURES_DIR.mkdir(exist_ok=True)

# Load datasets
days_data = pd.read_csv(
    DATA_DIR / "day.csv", index_col="instant"
)

hours_data = pd.read_csv(
    DATA_DIR / "hour.csv", index_col="instant"
)

# Parse dates
days_data["dteday"] = pd.to_datetime(days_data["dteday"])
hours_data["dteday"] = pd.to_datetime(hours_data["dteday"])

# Data validation
print("Duplicate daily dates:",
      days_data["dteday"].duplicated().sum())

print("Duplicate hourly observations:",
      hours_data.duplicated(subset=["dteday", "hr"]).sum())

print("Daily rental counts consistent:",
      (days_data["cnt"] ==
       days_data["casual"] + days_data["registered"]).all())

print("Hourly rental counts consistent:",
      (hours_data["cnt"] ==
       hours_data["casual"] + hours_data["registered"]).all())

print("Daily missing values:", days_data.isna().sum().sum())
print("Hourly missing values:", hours_data.isna().sum().sum())

# Year-over-year rental growth
average_daily_rentals = days_data.groupby("yr").agg(
    casual_average=("casual", "mean"),
    registered_average=("registered", "mean"),
    total=("cnt", "mean")
)

demand_increase = (
    average_daily_rentals.loc[1]
    - average_daily_rentals.loc[0]
)

percentage_growth = round(
    demand_increase * 100
    / average_daily_rentals.loc[0], 2
)

print("\nAverage daily rentals:")
print(average_daily_rentals)

print("\nPercentage growth:")
print(percentage_growth)

# Customer segmentation
casual_vs_registered_workingday = pd.pivot_table(
    days_data,
    index="workingday",
    values=["casual", "registered"],
    aggfunc="mean"
)

print("\nWorking-day demand comparison:")
print(casual_vs_registered_workingday)

sns.set_theme(style="whitegrid")

# Figure 1: Monthly rental patterns
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=days_data,
    x="mnth",
    y="cnt",
    hue="yr",
    errorbar=None
)

plt.xticks(range(1, 13))
plt.xlabel("Month")
plt.ylabel("Average Daily Rentals")
plt.title("Monthly Bike Rental Patterns: 2011 vs. 2012")
plt.legend(title="Year", labels=["2011", "2012"])
plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "monthly_rentals.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Figure 2: Customer segmentation
plt.figure(figsize=(9, 5))

sns.heatmap(
    casual_vs_registered_workingday,
    annot=True,
    fmt=".1f",
    cmap="Blues"
)

plt.yticks(
    [0.5, 1.5],
    ["Non-Working Day", "Working Day"],
    rotation=0
)

plt.xlabel("Rental Category")
plt.ylabel("Day Type")
plt.title("Average Daily Rentals by Customer Segment")
plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "customer_segmentation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Figure 3: Hourly registered rentals
hours_2011 = hours_data[hours_data["yr"] == 0]
hours_2012 = hours_data[hours_data["yr"] == 1]

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=hours_2011[hours_2011["workingday"] == 0],
    x="hr", y="registered",
    label="2011 - Non-Working",
    color="blue", linestyle="--",
    errorbar=None
)

sns.lineplot(
    data=hours_2011[hours_2011["workingday"] == 1],
    x="hr", y="registered",
    label="2011 - Working",
    color="orange", linestyle="--",
    errorbar=None
)

sns.lineplot(
    data=hours_2012[hours_2012["workingday"] == 0],
    x="hr", y="registered",
    label="2012 - Non-Working",
    color="blue",
    errorbar=None
)

sns.lineplot(
    data=hours_2012[hours_2012["workingday"] == 1],
    x="hr", y="registered",
    label="2012 - Working",
    color="orange",
    errorbar=None
)

plt.xticks(range(0, 24))
plt.xlabel("Hour of the Day")
plt.ylabel("Average Registered Rentals")
plt.title("Average Hourly Registered Rentals: 2011 vs. 2012")
plt.legend(title="Year & Day Type")
plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "registered_hourly_rentals.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nAll figures saved successfully.")
