
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("\nSTARTING KPI ANALYSIS")

# Create output folders
os.makedirs("outputs/tables", exist_ok=True)
os.makedirs("outputs/graphs", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Dataset columns
cbp_custody = "Children in CBP custody"
transfers = "Children transferred out of CBP custody"
hhs_care = "Children in HHS Care"
discharges = "Children discharged from HHS Care"

# Convert numeric columns safely
for column in [cbp_custody, transfers, hhs_care, discharges]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df = df.dropna(
    subset=[cbp_custody, transfers, hhs_care, discharges]
).copy()

# 1. Calculate operational ratios
print("\n1. CALCULATING OPERATIONAL RATIOS")

df["Transfer_Efficiency_Ratio"] = np.where(
    df[cbp_custody] > 0,
    df[transfers] / df[cbp_custody] * 100,
    np.nan
)

df["Discharge_Effectiveness_Ratio"] = np.where(
    df[hhs_care] > 0,
    df[discharges] / df[hhs_care] * 100,
    np.nan
)

# 2. Calculate reported pipeline throughput
print("2. CALCULATING PIPELINE THROUGHPUT")

df["Reported_Entries"] = df[transfers]
df["Reported_Exits"] = df[discharges]

df["Pipeline_Throughput_Ratio"] = np.where(
    df["Reported_Entries"] > 0,
    df["Reported_Exits"] / df["Reported_Entries"] * 100,
    np.nan
)

# 3. Calculate change in HHS care load
print("3. CALCULATING BACKLOG CHANGE")

df["HHS_Care_Load_Change"] = df[hhs_care].diff()

df["Backlog_Change_Percentage"] = (
    df["HHS_Care_Load_Change"] /
    df[hhs_care].shift(1).replace(0, np.nan)
) * 100

# 4. Calculate discharge stability
print("4. CALCULATING DISCHARGE STABILITY")

discharge_mean = df[discharges].mean()
discharge_std = df[discharges].std()

if discharge_mean != 0:
    discharge_cv = (discharge_std / discharge_mean) * 100
else:
    discharge_cv = np.nan

if pd.notna(discharge_cv):
    outcome_stability_score = max(0, 100 - discharge_cv)
else:
    outcome_stability_score = np.nan

# 5. Create KPI summary
print("5. GENERATING KPI SUMMARY")

kpi_summary = pd.DataFrame({
    "KPI": [
        "Average Transfer Efficiency Ratio (%)",
        "Average Discharge Effectiveness Ratio (%)",
        "Average Pipeline Throughput Ratio (%)",
        "Total HHS Care Load Increase/Decrease",
        "Average HHS Care Load Change",
        "Discharge Coefficient of Variation (%)",
        "Outcome Stability Score (Illustrative)"
    ],
    "Value": [
        df["Transfer_Efficiency_Ratio"].mean(),
        df["Discharge_Effectiveness_Ratio"].mean(),
        df["Pipeline_Throughput_Ratio"].mean(),
        df[hhs_care].iloc[-1] - df[hhs_care].iloc[0],
        df["HHS_Care_Load_Change"].mean(),
        discharge_cv,
        outcome_stability_score
    ]
})

kpi_summary["Value"] = kpi_summary["Value"].round(2)

kpi_summary.to_csv(
    "outputs/tables/kpi_summary.csv",
    index=False
)

# 6. Save detailed KPI dataset
df.to_csv(
    "outputs/tables/detailed_kpi_analysis.csv",
    index=False
)

# 7. Create KPI comparison graph
print("6. GENERATING KPI GRAPH")

plot_data = kpi_summary.iloc[:3].copy()

plt.figure(figsize=(11, 6))
sns.barplot(
    data=plot_data,
    x="KPI",
    y="Value"
)

plt.title("HHS Care Transition - KPI Comparison")
plt.xlabel("Key Performance Indicators")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()

plt.savefig(
    "outputs/graphs/kpi_comparison.png",
    dpi=300
)

plt.close()

# 8. Print results
print("\nKPI ANALYSIS COMPLETED SUCCESSFULLY")

print("\nKPI SUMMARY")
print(kpi_summary.to_string(index=False))

print("\nGenerated files:")
print("- outputs/tables/kpi_summary.csv")
print("- outputs/tables/detailed_kpi_analysis.csv")
print("- outputs/graphs/kpi_comparison.png")
