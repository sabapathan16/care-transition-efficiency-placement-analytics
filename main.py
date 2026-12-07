
import os
import runpy

print("=" * 70)
print("CARE TRANSITION EFFICIENCY & PLACEMENT OUTCOME ANALYTICS")
print("=" * 70)

# Check original dataset
dataset_path = "data/HHS_UAC_Dataset.csv"

if not os.path.exists(dataset_path):
    raise FileNotFoundError("Original HHS dataset not found!")

print("\nOriginal HHS dataset found successfully!")

# Project modules
modules = [
    ("STEP 1: DATA CLEANING",
     "data_cleaning/data_cleaning.py"),

    ("STEP 2: EXPLORATORY DATA ANALYSIS",
     "eda/exploratory_data_analysis.py"),

    ("STEP 3: KPI ANALYSIS",
     "kpi_analysis/kpi_analysis.py"),

    ("STEP 4: BOTTLENECK ANALYSIS",
     "bottleneck_analysis/bottleneck_analysis.py"),

    ("STEP 5: PLACEMENT OUTCOME ANALYSIS",
     "outcome_analysis/outcome_analysis.py")
]

# Execute all modules
for step_name, file_path in modules:

    print("\n" + "=" * 70)
    print(step_name)
    print("=" * 70)

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Module not found: {file_path}"
        )

    runpy.run_path(file_path, run_name="__main__")

    print(f"\n{step_name} COMPLETED SUCCESSFULLY")

print("\n" + "=" * 70)
print("COMPLETE PROJECT EXECUTION SUCCESSFUL")
print("=" * 70)

print("\nAll analytical modules executed successfully.")
print("Check outputs/graphs and outputs/tables for results.")
