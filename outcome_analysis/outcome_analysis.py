
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("\nSTARTING PLACEMENT OUTCOME ANALYSIS")

# Create output folders
os.makedirs("outputs/tables", exist_ok=True)
os.makedirs("outputs/graphs", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Dataset columns
hhs = "Children in HHS Care"
discharges = "Children discharged from HHS Care"

# Convert columns to numeric
for col in [hhs, discharges]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=[hhs, discharges]).copy()

# 1. Calculate discharge indicators
print("\n1. Calculating discharge indicators")

df["Discharge_Ratio_Percent"] = np.where(
    df[hhs] > 0,
    (df[discharges] / df[hhs]) * 100,
    np.nan
)

df["Care_Load_Change"] = df[hhs].diff()

# 2. Monthly outcome analysis
print("2. Generating monthly outcome analysis")

df["Year_Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_outcomes = df.groupby("Year_Month").agg(
    Average_HHS_Care_Load=(hhs, "mean"),
    Average_HHS_Discharges=(discharges, "mean"),
    Total_Reported_Discharges=(discharges, "sum"),
    Average_Discharge_Ratio=("Discharge_Ratio_Percent", "mean"),
    Reported_Observations=(discharges, "count")
).reset_index()

monthly_outcomes.to_csv(
    "outputs/tables/monthly_outcome_analysis.csv",
    index=False
)

# 3. Overall outcome summary
print("3. Generating outcome summary")

outcome_summary = pd.DataFrame({
    "Metric": [
        "Total Reported HHS Discharges",
        "Average HHS Discharges",
        "Maximum HHS Discharges",
        "Minimum HHS Discharges",
        "Average HHS Care Load",
        "Average Discharge Ratio (%)",
        "Discharge Standard Deviation",
        "Discharge Coefficient of Variation (%)",
        "Total HHS Care Load Change"
    ],
    "Value": [
        df[discharges].sum(),
        df[discharges].mean(),
        df[discharges].max(),
        df[discharges].min(),
        df[hhs].mean(),
        df["Discharge_Ratio_Percent"].mean(),
        df[discharges].std(),
        (df[discharges].std() / df[discharges].mean()) * 100,
        df[hhs].iloc[-1] - df[hhs].iloc[0]
    ]
})

outcome_summary["Value"] = outcome_summary["Value"].round(2)

outcome_summary.to_csv(
    "outputs/tables/placement_outcome_summary.csv",
    index=False
)

# 4. Discharge trend graph
print("4. Creating discharge trend graph")

plt.figure(figsize=(14, 6))

plt.plot(
    df["Date"],
    df[discharges],
    linewidth=1.5
)

plt.title("Historical HHS Discharge Trends", fontsize=15)
plt.xlabel("Date")
plt.ylabel("Reported HHS Discharges")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/graphs/placement_discharge_trend.png",
    dpi=300
)

plt.close()

# 5. Monthly discharge graph
print("5. Creating monthly discharge graph")

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_outcomes["Year_Month"],
    monthly_outcomes["Average_HHS_Discharges"],
    marker="o"
)

plt.title("Monthly Average HHS Discharges", fontsize=15)
plt.xlabel("Month")
plt.ylabel("Average Reported Discharges")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig(
    "outputs/graphs/monthly_discharge_outcomes.png",
    dpi=300
)

plt.close()

# 6. Compare care load and discharges
print("6. Creating care load comparison graph")

fig, ax1 = plt.subplots(figsize=(14, 6))

ax1.plot(
    df["Date"],
    df[hhs],
    label="HHS Care Load"
)

ax1.set_xlabel("Date")
ax1.set_ylabel("Children in HHS Care")

ax2 = ax1.twinx()

ax2.plot(
    df["Date"],
    df[discharges],
    label="HHS Discharges",
    linestyle="--"
)

ax2.set_ylabel("Reported HHS Discharges")

plt.title("HHS Care Load and Discharge Comparison")
fig.autofmt_xdate()
fig.tight_layout()

plt.savefig(
    "outputs/graphs/care_load_discharge_comparison.png",
    dpi=300
)

plt.close()

# 7. Save detailed outcome data
df.to_csv(
    "outputs/tables/detailed_outcome_analysis.csv",
    index=False
)

# 8. Display final summary
print("\nPLACEMENT OUTCOME ANALYSIS COMPLETED")

print("\nOUTCOME SUMMARY")
print(outcome_summary.to_string(index=False))

print("\nGenerated files:")
print("- outputs/tables/monthly_outcome_analysis.csv")
print("- outputs/tables/placement_outcome_summary.csv")
print("- outputs/tables/detailed_outcome_analysis.csv")
print("- outputs/graphs/placement_discharge_trend.png")
print("- outputs/graphs/monthly_discharge_outcomes.png")
print("- outputs/graphs/care_load_discharge_comparison.png")

print("\nNOTE:")
print("HHS discharges are reported as aggregate exits.")
print("They are not independently verified sponsor reunifications.")
