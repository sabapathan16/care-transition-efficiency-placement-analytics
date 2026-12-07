
# Care Transition Efficiency & Placement Outcome Analytics

### HHS Unaccompanied Alien Children (UAC) Program

**Python | Data Analytics | Exploratory Data Analysis | KPI Analysis | Operational Analytics**

---

## 1. Project Overview

Care Transition Efficiency & Placement Outcome Analytics is a data analytics project designed to examine operational trends in the U.S. Department of Health and Human Services (HHS) Unaccompanied Alien Children (UAC) Program.

The project analyzes publicly available aggregate data to understand care load patterns, CBP-to-HHS transfer activity, reported discharges, operational pressure indicators, and placement-related outcomes.

Python-based data processing, exploratory analysis, KPI calculations, and visualization techniques are used to identify trends and support evidence-based operational insights.

## 2. Problem Statement

Managing the transition of unaccompanied children from Customs and Border Protection (CBP) custody to HHS care involves multiple operational stages.

Understanding changes in custody levels, transfer activity, care load, and reported discharges can help identify patterns that may indicate operational pressure.

This project uses historical aggregate data to examine these indicators and highlight areas that may require further operational investigation.

## 3. Project Objectives

- Analyze CBP custody and transfer trends.
- Examine historical HHS care load patterns.
- Calculate operational performance indicators.
- Identify potential bottleneck and capacity-pressure patterns.
- Analyze reported HHS discharge trends.
- Generate meaningful visualizations and analytical summaries.
- Support data-driven understanding of care transition operations.

## 4. Dataset Description

**Dataset:** HHS Unaccompanied Alien Children Program

The dataset contains aggregate reported observations, including:

| Column | Description |
|---|---|
| Date | Reporting date |
| Children apprehended and placed in CBP custody | Reported apprehensions and CBP custody entries |
| Children in CBP custody | Reported CBP custody population |
| Children transferred out of CBP custody | Reported transfers out of CBP custody |
| Children in HHS Care | Reported HHS care population |
| Children discharged from HHS Care | Reported HHS discharges |

### Dataset Processing

- Original records: 1,170
- Completely empty rows removed: 450
- Valid dated records retained: 720
- Reporting period: January 2023 – December 2025

## 5. Technologies Used

- Python 3.10
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code
- Git and GitHub

## 6. Project Structure

```text
Care Transition Efficiency & Placement Outcome Analytics/
│
├── main.py
├── README.md
│
├── data/
│   ├── HHS_UAC_Dataset.csv
│   └── cleaned_dataset.csv
│
├── data_cleaning/
│   └── data_cleaning.py
│
├── eda/
│   └── exploratory_data_analysis.py
│
├── kpi_analysis/
│   └── kpi_analysis.py
│
├── bottleneck_analysis/
│   └── bottleneck_analysis.py
│
├── outcome_analysis/
│   └── outcome_analysis.py
│
├── outputs/
│   ├── graphs/
│   ├── tables/
│   └── reports/
│
├── streamlit_app/
└── scripts/
```

## 7. Analytical Workflow

### Step 1: Data Cleaning

- Load the original HHS dataset.
- Remove completely empty records.
- Convert date fields into datetime format.
- Convert numeric columns into appropriate data types.
- Sort records chronologically.
- Generate a data quality report.

### Step 2: Exploratory Data Analysis (EDA)

- Generate descriptive statistics.
- Analyze historical HHS care load.
- Examine CBP custody and transfer trends.
- Analyze reported HHS discharges.
- Generate monthly analysis.
- Examine correlations among numerical indicators.

### Step 3: KPI Analysis

The project calculates the following indicators:

**Transfer Efficiency Ratio**

Transfers out of CBP custody divided by reported CBP custody, multiplied by 100.

**Discharge Effectiveness Ratio**

Reported HHS discharges divided by reported HHS care load, multiplied by 100.

**Pipeline Throughput Comparison**

Reported HHS discharges divided by reported CBP transfers, multiplied by 100.

**Care Load Change**

Difference between consecutive reported HHS care load observations.

**Discharge Variability**

Coefficient of variation of reported HHS discharges.

**Illustrative Outcome Stability Score**

An exploratory indicator calculated as:

100 minus discharge coefficient of variation, with a minimum value of zero.

### Step 4: Bottleneck Analysis

- Examine HHS care load pressure patterns.
- Calculate CBP custody and transfer differences.
- Analyze HHS care load changes.
- Identify observations with high care load.
- Identify unusually high care load increases.

### Step 5: Placement Outcome Analysis

- Calculate reported discharge indicators.
- Analyze monthly discharge patterns.
- Generate discharge trend visualizations.
- Compare HHS care load and reported discharges.
- Generate placement outcome summary tables.

## 8. Key Analytical Results

| Indicator | Result |
|---|---:|
| Valid dated observations | 720 |
| Average HHS care load | 6,061.28 |
| Average CBP transfer efficiency ratio | 69.10% |
| Average discharge effectiveness ratio | 2.37% |
| Average pipeline throughput comparison | 201.35% |
| Total reported HHS discharges | 124,853 |
| Discharge coefficient of variation | 72.49% |
| High care load observations | 73 |

*Results are based on the current cleaned dataset and the project's exploratory calculation methods.*

## 9. Generated Visualizations

The project generates the following graphs:

- Historical HHS care load trend
- CBP transfer trend
- HHS discharge trend
- Monthly average care load
- Correlation heatmap
- KPI comparison
- HHS bottleneck analysis
- CBP transfer gap analysis
- HHS care load change analysis
- Monthly discharge outcomes
- Care load and discharge comparison

Generated graphs are saved in `outputs/graphs/`.

Generated analytical tables are saved in `outputs/tables/`.

## 10. Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd "Care Transition Efficiency & Placement Outcome Analytics"
```

Install required packages:

```bash
python -m pip install pandas numpy matplotlib seaborn streamlit plotly openpyxl reportlab scipy
```

## 11. How to Run

Execute the complete analytical workflow:

```bash
python main.py
```

The script automatically executes all five analytical stages and generates the corresponding graphs and tables.

## 12. Project Limitations

- The dataset contains aggregate observations rather than individual child-level records.
- Individual transition or waiting times cannot be calculated.
- Reported HHS discharges are not independently verified sponsor reunifications.
- Transfer and discharge ratios are exploratory operational indicators, not official performance measures.
- Reporting gaps may affect monthly and trend-based interpretations.
- Correlation does not establish causation.
- The pipeline throughput comparison may involve different reporting cohorts and should not be interpreted as a cohort-based success rate.

## 13. Conclusion

This project demonstrates how Python-based data analytics can be applied to public operational datasets to examine care load patterns, transfer activity, reported discharges, and potential operational pressure.

The analytical workflow combines data cleaning, exploratory data analysis, KPI calculations, bottleneck analysis, and placement outcome analysis.

The findings provide an exploratory foundation for understanding reported operational trends and identifying areas for further investigation.

## 14. Author

**Saba Pathan**

M.Pharm | Data Analytics Project

Skills Demonstrated:
- Python
- Data Cleaning
- Exploratory Data Analysis
- Pandas and NumPy
- Data Visualization
- KPI Development
- Operational Analytics
- Git and GitHub

---

*This project is developed for educational and analytical purposes using publicly available aggregate data.*
