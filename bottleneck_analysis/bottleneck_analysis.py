
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("\nSTARTING BOTTLENECK ANALYSIS")

# Create output folders
os.makedirs("outputs/tables", exist_ok=True)
os.makedirs("outputs/graphs", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Column names
cbp = "Children in CBP custody"
transfers = "Children transferred out of CBP custody"
hhs = "Children in HHS Care"
discharges = "Children discharged from HHS Care"

# Convert relevant columns to numeric
for col in [cbp, transfers, hhs, discharges]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=[cbp, transfers, hhs, discharges]).copy()

# 1. Calculate operational pressure indicators
print("\n1. Calculating operational pressure indicators")

df["HHS_Care_Load_Change"] = df[hhs].diff()

df["CBP_Transfer_Gap"] = df[cbp] - df[transfers]

df["HHS_Discharge_Gap"] = df[hhs] - df[discharges]

# Identify unusually high care load using the 90th percentile
high_load_threshold = df[hhs].quantile(0.90)

df["High_Care_Load_Flag"] = np.where(
    df[hhs] >= high_load_threshold,
    "High Care Load",
    "Normal Care Load"
)

# Identify unusually large increases in care load
change_threshold = df["HHS_Care_Load_Change"].quantile(0.90)

df["High_Backlog_Increase_Flag"] = np.where(
    df["HHS_Care_Load_Change"] > change_threshold,
    "High Increase",
    "Normal Change"
)

# 2. Generate bottleneck summary
print("2. Generating bottleneck summary")

bottleneck_summary = pd.DataFrame({
    "Indicator": [
        "Average CBP Custody",
        "Average CBP Transfers",
        "Average CBP Transfer Gap",
        "Average HHS Care Load",
        "Average HHS Discharges",
        "Average HHS Discharge Gap",
        "90th Percentile HHS Care Load",
        "Number of High Care Load Observations",
        "Number of High Backlog Increase Observations"
    ],
    "Value": [
        df[cbp].mean(),
        df[transfers].mean(),
        df["CBP_Transfer_Gap"].mean(),
        df[hhs].mean(),
        df[discharges].mean(),
        df["HHS_Discharge_Gap"].mean(),
        high_load_threshold,
        (df["High_Care_Load_Flag"] == "High Care Load").sum(),
        (df["High_Backlog_Increase_Flag"] == "High Increase").sum()
    ]
})

bottleneck_summary["Value"] = bottleneck_summary["Value"].round(2)

bottleneck_summary.to_csv(
    "outputs/tables/bottleneck_summary.csv",
    index=False
)

# 3. Save detailed bottleneck observations
df.to_csv(
    "outputs/tables/detailed_bottleneck_analysis.csv",
    index=False
)

# 4. Plot HHS care load with high-pressure threshold
print("3. Generating HHS care load pressure graph")

plt.figure(figsize=(14, 6))

plt.plot(
    df["Date"],
    df[hhs],
    label="HHS Care Load",
    linewidth=1.5
)

plt.axhline(
    high_load_threshold,
    linestyle="--",
    label="90th Percentile Threshold"
)

plt.title("HHS Care Load and High-Pressure Threshold")
plt.xlabel("Date")
plt.ylabel("Children in HHS Care")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/graphs/hhs_bottleneck_analysis.png",
    dpi=300
)

plt.close()

# 5. Plot CBP transfer gap
print("4. Generating CBP transfer gap graph")

plt.figure(figsize=(14, 6))

plt.plot(
    df["Date"],
    df["CBP_Transfer_Gap"],
    linewidth=1.5
)

plt.axhline(0, linestyle="--")

plt.title("CBP Custody Minus Reported Transfers")
plt.xlabel("Date")
plt.ylabel("Difference in Reported Counts")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/graphs/cbp_transfer_gap.png",
    dpi=300
)

plt.close()

# 6. Plot HHS care load change
print("5. Generating HHS care load change graph")

plt.figure(figsize=(14, 6))

plt.plot(
    df["Date"],
    df["HHS_Care_Load_Change"],
    linewidth=1
)

plt.axhline(0, linestyle="--")

plt.title("Change in HHS Care Load Between Reported Observations")
plt.xlabel("Date")
plt.ylabel("Change in Children in HHS Care")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/graphs/hhs_backlog_change.png",
    dpi=300
)

plt.close()

# 7. Print final results
print("\nBOTTLENECK ANALYSIS COMPLETED")

print("\nBOTTLENECK SUMMARY")
print(bottleneck_summary.to_string(index=False))

print("\nGenerated output files:")
print("- outputs/tables/bottleneck_summary.csv")
print("- outputs/tables/detailed_bottleneck_analysis.csv")
print("- outputs/graphs/hhs_bottleneck_analysis.png")
print("- outputs/graphs/cbp_transfer_gap.png")
print("- outputs/graphs/hhs_backlog_change.png")
