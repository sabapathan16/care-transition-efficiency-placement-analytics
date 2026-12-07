
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Care Transition Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# 2. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "cleaned_dataset.csv"
TABLES_DIR = BASE_DIR / "outputs" / "tables"

# Dataset column names
DATE = "Date"
CBP_CUSTODY = "Children in CBP custody"
CBP_TRANSFERS = "Children transferred out of CBP custody"
HHS_CARE = "Children in HHS Care"
HHS_DISCHARGES = "Children discharged from HHS Care"
APPREHENSIONS = "Children apprehended and placed in CBP custody*"

# --------------------------------------------------
# 3. CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    [data-testid="stSidebar"] {
        background-color: #10243a;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    .dashboard-subtitle {
        color: #64748b;
        font-size: 15px;
        margin-bottom: 20px;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e5eaf1;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 7px rgba(0,0,0,0.04);
    }

    h1, h2, h3 {
        color: #17324d;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 4. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_dataset():
    df = pd.read_csv(DATA_PATH)

    df[DATE] = pd.to_datetime(df[DATE], errors="coerce")

    numeric_columns = [
        APPREHENSIONS,
        CBP_CUSTODY,
        CBP_TRANSFERS,
        HHS_CARE,
        HHS_DISCHARGES
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column].astype(str).str.replace(",", ""),
                errors="coerce"
            )

    df = df.dropna(subset=[DATE])
    df = df.sort_values(DATE).reset_index(drop=True)

    return df


if not DATA_PATH.exists():
    st.error("Cleaned dataset not found. Please run python main.py from the project root.")
    st.stop()

try:
    df = load_dataset()
except Exception as error:
    st.error(f"Unable to load the dataset: {error}")
    st.stop()

required_columns = [
    DATE,
    CBP_CUSTODY,
    CBP_TRANSFERS,
    HHS_CARE,
    HHS_DISCHARGES
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(f"Required dataset columns are missing: {missing_columns}")
    st.stop()

# --------------------------------------------------
# 5. SIDEBAR
# --------------------------------------------------

st.sidebar.title("📊 Care Analytics")
st.sidebar.caption("HHS Unaccompanied Alien Children Program")

st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Care Load Analysis",
        "CBP Transfer Analysis",
        "KPI Analysis",
        "Placement Outcomes",
        "Data Explorer"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Dataset: HHS UAC Program")
st.sidebar.caption("Analysis period: 2023–2025")
st.sidebar.caption("Developed by Saba Pathan | M.Pharm")

# --------------------------------------------------
# 6. DATE FILTER
# --------------------------------------------------

minimum_date = df[DATE].min().date()
maximum_date = df[DATE].max().date()

st.sidebar.subheader("Reporting Date Filter")

selected_dates = st.sidebar.date_input(
    "Select date range",
    value=(minimum_date, maximum_date),
    min_value=minimum_date,
    max_value=maximum_date
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = minimum_date
    end_date = maximum_date

filtered_df = df[
    (df[DATE].dt.date >= start_date) &
    (df[DATE].dt.date <= end_date)
].copy()

# --------------------------------------------------
# 7. CALCULATE FILTERED INDICATORS
# --------------------------------------------------

avg_care_load = filtered_df[HHS_CARE].mean()

transfer_ratio = (
    filtered_df[CBP_TRANSFERS]
    / filtered_df[CBP_CUSTODY].where(filtered_df[CBP_CUSTODY] != 0)
).mean() * 100

discharge_ratio = (
    filtered_df[HHS_DISCHARGES]
    / filtered_df[HHS_CARE].where(filtered_df[HHS_CARE] != 0)
).mean() * 100

total_discharges = filtered_df[HHS_DISCHARGES].sum()

# --------------------------------------------------
# 8. HEADER
# --------------------------------------------------

st.title("Care Transition Efficiency & Placement Outcome Analytics")

st.markdown(
    '<p class="dashboard-subtitle">'
    'Interactive operational analytics dashboard | '
    'HHS Unaccompanied Alien Children Program'
    '</p>',
    unsafe_allow_html=True
)

st.caption(
    f"Reporting period: {start_date.strftime('%d %b %Y')} "
    f"to {end_date.strftime('%d %b %Y')} | "
    f"{len(filtered_df):,} reported observations"
)
# --------------------------------------------------
# 9. OVERVIEW PAGE
# --------------------------------------------------

if page == "Overview":

    st.subheader("Operational Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average HHS Care Load",
        f"{avg_care_load:,.0f}" if pd.notna(avg_care_load) else "N/A"
    )

    col2.metric(
        "Transfer Efficiency Ratio",
        f"{transfer_ratio:.2f}%" if pd.notna(transfer_ratio) else "N/A"
    )

    col3.metric(
        "Discharge Effectiveness Ratio",
        f"{discharge_ratio:.2f}%" if pd.notna(discharge_ratio) else "N/A"
    )

    col4.metric(
        "Total Reported Discharges",
        f"{total_discharges:,.0f}"
    )

    st.markdown("---")

    st.subheader("Historical HHS Care Load")

    fig = px.line(
        filtered_df,
        x=DATE,
        y=HHS_CARE,
        title="HHS Care Load Over Time",
        labels={
            DATE: "Reporting Date",
            HHS_CARE: "Children in HHS Care"
        }
    )

    fig.update_layout(
        template="plotly_white",
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("CBP Transfers and HHS Discharges")

    fig2 = px.line(
        filtered_df,
        x=DATE,
        y=[CBP_TRANSFERS, HHS_DISCHARGES],
        labels={
            DATE: "Reporting Date",
            "value": "Reported Children",
            "variable": "Indicator"
        },
        title="Reported Transfers and Discharges"
    )

    fig2.update_layout(template="plotly_white")

    st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# 10. CARE LOAD ANALYSIS
# --------------------------------------------------

elif page == "Care Load Analysis":

    st.subheader("HHS Care Load Analysis")

    fig = px.line(
        filtered_df,
        x=DATE,
        y=HHS_CARE,
        title="Historical HHS Care Load",
        labels={
            DATE: "Date",
            HHS_CARE: "Children in HHS Care"
        }
    )

    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

    care_load_change = filtered_df[HHS_CARE].diff()

    fig2 = px.bar(
        x=filtered_df[DATE],
        y=care_load_change,
        title="Change in HHS Care Load Between Reported Observations",
        labels={
            "x": "Reporting Date",
            "y": "Change in Care Load"
        }
    )

    fig2.update_layout(template="plotly_white")
    st.plotly_chart(fig2, use_container_width=True)

    st.info(
        "Care load changes compare consecutive reported observations. "
        "They do not measure individual waiting times."
    )

# --------------------------------------------------
# 11. CBP TRANSFER ANALYSIS
# --------------------------------------------------

elif page == "CBP Transfer Analysis":

    st.subheader("CBP Custody and Transfer Analysis")

    fig = px.line(
        filtered_df,
        x=DATE,
        y=[CBP_CUSTODY, CBP_TRANSFERS],
        title="CBP Custody vs Transfers",
        labels={
            DATE: "Reporting Date",
            "value": "Reported Children",
            "variable": "Indicator"
        }
    )

    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

    transfer_gap = (
        filtered_df[CBP_CUSTODY] -
        filtered_df[CBP_TRANSFERS]
    )

    fig2 = px.line(
        x=filtered_df[DATE],
        y=transfer_gap,
        title="CBP Custody Minus Reported Transfers",
        labels={
            "x": "Reporting Date",
            "y": "Aggregate Difference"
        }
    )

    fig2.update_layout(template="plotly_white")
    st.plotly_chart(fig2, use_container_width=True)

    st.info(
        "The difference between custody and transfers is an aggregate "
        "comparison indicator, not a measured transfer queue."
    )

# --------------------------------------------------
# 12. KPI ANALYSIS
# --------------------------------------------------

elif page == "KPI Analysis":

    st.subheader("Key Performance Indicators")

    kpi_data = {
        "Transfer Efficiency Ratio (%)": transfer_ratio,
        "Discharge Effectiveness Ratio (%)": discharge_ratio,
        "Average HHS Care Load": avg_care_load,
        "Total Reported HHS Discharges": total_discharges
    }

    kpi_df = pd.DataFrame(
        list(kpi_data.items()),
        columns=["Indicator", "Value"]
    )

    st.dataframe(
        kpi_df,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        kpi_df.iloc[:2],
        x="Indicator",
        y="Value",
        title="Operational Ratios",
        text_auto=".2f"
    )

    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "These ratios are exploratory aggregate indicators. "
        "They are not official HHS performance measures."
    )

    summary_path = TABLES_DIR / "kpi_summary.csv"

    if summary_path.exists():
        st.subheader("Full KPI Analysis Summary")
        summary = pd.read_csv(summary_path)
        st.dataframe(summary, use_container_width=True)

        st.download_button(
            "Download KPI Summary",
            data=summary.to_csv(index=False).encode("utf-8"),
            file_name="kpi_summary.csv",
            mime="text/csv"
        )

# --------------------------------------------------
# 13. PLACEMENT OUTCOME ANALYSIS
# --------------------------------------------------

elif page == "Placement Outcomes":

    st.subheader("HHS Placement Outcome Analysis")

    fig = px.line(
        filtered_df,
        x=DATE,
        y=HHS_DISCHARGES,
        title="Historical Reported HHS Discharges",
        labels={
            DATE: "Reporting Date",
            HHS_DISCHARGES: "Reported Discharges"
        }
    )

    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

    monthly = (
        filtered_df.assign(
            Year_Month=filtered_df[DATE].dt.to_period("M").astype(str)
        )
        .groupby("Year_Month")
        .agg(
            Average_Discharges=(HHS_DISCHARGES, "mean"),
            Total_Discharges=(HHS_DISCHARGES, "sum")
        )
        .reset_index()
    )

    fig2 = px.bar(
        monthly,
        x="Year_Month",
        y="Average_Discharges",
        title="Monthly Average Reported Discharges",
        labels={
            "Year_Month": "Month",
            "Average_Discharges": "Average Discharges"
        }
    )

    fig2.update_layout(
        template="plotly_white",
        xaxis_tickangle=-45
    )

    st.plotly_chart(fig2, use_container_width=True)

    outcome_path = TABLES_DIR / "placement_outcome_summary.csv"

    if outcome_path.exists():
        st.subheader("Placement Outcome Summary")
        outcome = pd.read_csv(outcome_path)
        st.dataframe(outcome, use_container_width=True)

    st.info(
        "Reported HHS discharges are aggregate exits. "
        "They are not independently verified sponsor reunifications."
    )

# --------------------------------------------------
# 14. DATA EXPLORER
# --------------------------------------------------

elif page == "Data Explorer":

    st.subheader("Explore Reported Dataset")

    st.write(
        f"Showing {len(filtered_df):,} observations "
        "for the selected reporting period."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Filtered Dataset (CSV)",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="filtered_hhs_uac_dataset.csv",
        mime="text/csv"
    )

    st.subheader("Descriptive Statistics")

    st.dataframe(
        filtered_df.describe().round(2),
        use_container_width=True
    )

# --------------------------------------------------
# 15. FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Developed by Saba Pathan | M.Pharm | "
    "Care Transition Efficiency & Placement Outcome Analytics"
)

st.caption(
    "Educational and exploratory analysis using aggregate "
    "publicly available HHS UAC program data."
)
