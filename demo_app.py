
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="URJELYT | UrjaX",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ URJELYT")
st.subheader("AI-Powered Energy Demand Forecasting")
st.write("Team: UrjaX")
st.divider()

st.header("🚀 Project Overview")

st.write("""
URJELYT is an AI-powered energy demand forecasting
solution developed by Team UrjaX.

Our objective is to support better electricity demand
planning and grid balancing through data-driven
forecasting.

The system aims to help utilities understand demand
patterns and improve operational planning.
""")

st.info(
    "This is a public demonstration using synthetic "
    "illustrative data. It is not connected to the "
    "official hackathon dataset or trained model."
)

st.warning(
    "DEMO MODE: This dashboard uses synthetic illustrative "
    "data. It is not connected to the official hackathon "
    "dataset or trained forecasting model."
)

st.divider()

st.header("Illustrative Energy Demand Dashboard")

hour = st.slider(
    "Select hour",
    min_value=0,
    max_value=23,
    value=12
)

# Synthetic example data only
hours = np.arange(24)

demand = (
    100
    + 25 * np.sin((hours - 6) * np.pi / 12)
    + 10 * np.sin(hours * np.pi / 6)
)

df = pd.DataFrame({
    "Hour": hours,
    "Illustrative Demand (kWh)": demand
})

selected_demand = float(df.loc[
    df["Hour"] == hour,
    "Illustrative Demand (kWh)"
].iloc[0])

col1, col2 = st.columns(2)

col1.metric("Selected Hour", f"{hour}:00")
col2.metric(
    "Illustrative Demand",
    f"{selected_demand:.2f} kWh"
)

st.subheader("Illustrative 24-Hour Demand Profile")
st.line_chart(
    df.set_index("Hour")
)

st.caption(
    "URJELYT | UrjaX | Synthetic demonstration only"
)
st.divider()

st.header("⚡ Peak Demand Analysis")

peak_row = df.loc[
    df["Illustrative Demand (kWh)"].idxmax()
]

peak_hour = int(peak_row["Hour"])
peak_demand = float(
    peak_row["Illustrative Demand (kWh)"]
)

col1, col2 = st.columns(2)

col1.metric(
    "Peak Demand Hour",
    f"{peak_hour}:00"
)

col2.metric(
    "Maximum Illustrative Demand",
    f"{peak_demand:.2f} kWh"
)

st.write(
    f"Highest illustrative demand occurs at {peak_hour}:00."
)
st.divider()

st.header("⚡ Load Balancing Insights")

if peak_demand > 120:
    st.warning(
        "High illustrative demand detected. "
        "Consider shifting flexible loads to "
        "lower-demand hours."
    )
else:
    st.success(
        "Illustrative demand is within the "
        "selected demonstration threshold."
    )

low_demand_hour = int(
    df.loc[
        df["Illustrative Demand (kWh)"].idxmin(),
        "Hour"
    ]
)

st.metric(
    "Lowest Demand Hour",
    f"{low_demand_hour}:00"
)

st.info(
    "Illustrative recommendation: Schedule "
    "flexible electricity usage during lower-demand "
    "hours where operationally feasible."
)

st.caption(
    "Synthetic demonstration only — "
    "not a real grid-control recommendation."
)
st.divider()

st.header("👥 About Team UrjaX")

st.subheader("Project: URJELYT")

st.write("""
URJELYT is an AI-powered energy demand forecasting
project developed by Team UrjaX.

Our mission is to support smarter electricity demand
planning and improved grid balancing through
data-driven insights.
""")

st.markdown("### Our Project Goals")

st.markdown("""
- Forecast electricity demand patterns.
- Identify peak and low-demand periods.
- Support better load-balancing decisions.
- Explore AI applications in power systems.
""")

st.info(
    "Team UrjaX | Odisha Energy Innovation Hackathon 2027"
)
st.divider()

st.header("📊 Project Performance & Impact")

st.write(
    "This section presents illustrative project objectives, "
    "not measured model performance."
)

col1, col2, col3 = st.columns(3)

col1.metric("Forecasting", "AI-Based")
col2.metric("Time Interval", "15 Minutes")
col3.metric("Application", "Grid Balancing")

st.subheader("Expected Project Impact")

st.markdown("""
- Better understanding of electricity demand patterns.
- Early identification of peak-demand periods.
- Improved support for grid-planning decisions.
- Exploration of data-driven energy management.
""")

st.warning(
    "No actual forecasting accuracy or operational impact "
    "is claimed in this synthetic public demonstration."
)


