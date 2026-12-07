
import os
import pandas as pd

print("\nStarting Data Cleaning...")

# Load original dataset
input_path = "data/HHS_UAC_Dataset.csv"

if not os.path.exists(input_path):
    raise FileNotFoundError("Original HHS dataset not found!")

df = pd.read_csv(input_path)

print("Original dataset shape:", df.shape)

# Remove completely empty rows
empty_rows = df.isnull().all(axis=1).sum()
df = df.dropna(how="all").copy()

# Convert date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

invalid_dates = df["Date"].isna().sum()
df = df.dropna(subset=["Date"]).copy()

# Convert numerical columns
numeric_columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# Sort records by date
df = df.sort_values("Date").reset_index(drop=True)

# Create output folders
os.makedirs("outputs/tables", exist_ok=True)

# Save cleaned dataset
df.to_csv("data/cleaned_dataset.csv", index=False)

# Generate quality report
quality_report = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Empty Rows Removed",
        "Invalid Dates Removed",
        "Final Records",
        "Duplicate Dates",
        "Remaining Missing Values"
    ],
    "Value": [
        1170,
        empty_rows,
        invalid_dates,
        len(df),
        df["Date"].duplicated().sum(),
        df.isnull().sum().sum()
    ]
})

quality_report.to_csv(
    "outputs/tables/data_quality_report.csv",
    index=False
)

print("\nDATA CLEANING COMPLETED")
print("Final dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")
print("Data quality report generated!")
