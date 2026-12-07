
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("\nSTARTING EXPLORATORY DATA ANALYSIS")

# Create output folders
os.makedirs("outputs/graphs", exist_ok=True)
os.makedirs("outputs/tables", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])

# Sort data by date
df = df.sort_values("Date").reset_index(drop=True)

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Set professional graph style
sns.set_theme(style="whitegrid")

# Column names
care = "Children in HHS Care"
transfers = "Children transferred out of CBP custody"
discharges = "Children discharged from HHS Care"
cbp = "Children in CBP custody"

# 1. Descriptive statistics
print("\n1. GENERATING DESCRIPTIVE STATISTICS")

descriptive_stats = df.describe().round(2)

descriptive_stats.to_csv(
    "outputs/tables/descriptive_statistics.csv"
)

# 2. Historical HHS care load
print("2. Generating HHS care load graph")

plt.figure(figsize=(14, 6))
plt.plot(df["Date"], df[care], linewidth=1.5)

plt.title("Historical HHS Care Load", fontsize=16)
plt.xlabel("Date")
plt.ylabel("Number of Children in HHS Care")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/graphs/hhs_care_load.png", dpi=300)
plt.close()

# 3. CBP custody and transfers
print("3. Generating CBP transfer graph")

plt.figure(figsize=(14, 6))
plt.plot(df["Date"], df[cbp], label="Children in CBP Custody")
plt.plot(df["Date"], df[transfers], label="Children Transferred Out")

plt.title("CBP Custody and Transfer Trends", fontsize=16)
plt.xlabel("Date")
plt.ylabel("Number of Children")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/graphs/cbp_transfers.png", dpi=300)
plt.close()

# 4. HHS discharges
print("4. Generating HHS discharge graph")

plt.figure(figsize=(14, 6))
plt.plot(df["Date"], df[discharges], linewidth=1.5)

plt.title("HHS Discharge Trends", fontsize=16)
plt.xlabel("Date")
plt.ylabel("Children Discharged")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/graphs/hhs_discharges.png", dpi=300)
plt.close()

# 5. Monthly analysis of reported observations
print("5. Generating monthly analysis")

df["Year_Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_analysis = df.groupby("Year_Month").agg(
    Average_HHS_Care_Load=(care, "mean"),
    Average_CBP_Custody=(cbp, "mean"),
    Average_Transfers=(transfers, "mean"),
    Average_HHS_Discharges=(discharges, "mean"),
    Reported_Observations=(care, "count")
).reset_index()

monthly_analysis.to_csv(
    "outputs/tables/monthly_analysis.csv",
    index=False
)

plt.figure(figsize=(14, 6))
plt.plot(
    monthly_analysis["Year_Month"],
    monthly_analysis["Average_HHS_Care_Load"],
    marker="o"
)

plt.title("Monthly Average HHS Care Load", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Average HHS Care Load")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("outputs/graphs/monthly_care_load.png", dpi=300)
plt.close()

# 6. Correlation heatmap
print("6. Generating correlation heatmap")

numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(10, 7))
sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Between HHS Program Variables", fontsize=15)
plt.tight_layout()

plt.savefig("outputs/graphs/correlation_heatmap.png", dpi=300)
plt.close()

# Final summary
print("\nEDA COMPLETED SUCCESSFULLY")
print("Graphs saved in outputs/graphs/")
print("Tables saved in outputs/tables/")

print("\nGenerated graph files:")
for file in os.listdir("outputs/graphs"):
    print("-", file)

print("\nGenerated table files:")
for file in os.listdir("outputs/tables"):
    print("-", file)
