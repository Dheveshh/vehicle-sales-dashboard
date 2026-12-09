
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Vehicle Analytics Dashboard",
    page_icon="🚗",
    layout="wide"
)


# --------------------------------
# 2. CUSTOM NAVY BLUE THEME
# --------------------------------

st.markdown("""
<style>

/* Main dashboard background */
.stApp {
    background-color: #0B1B33;
    color: #FFFFFF;
}

/* Dashboard spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Main headings */
h1, h2, h3 {
    color: #FFFFFF !important;
}

/* General dashboard text */
p, label, .stMarkdown {
    color: #E6EDF7;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102746;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #17365D;
    border: 1px solid #31547C;
    padding: 22px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.2);
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #D6E4F0 !important;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* Selection boxes */
[data-baseweb="select"] > div {
    background-color: #17365D;
    color: #FFFFFF;
}

/* Data table */
[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #31547C;
}

/* Captions */
.stCaption {
    color: #B8C9DD !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# 3. LOAD CSV DATA
# --------------------------------

df = pd.read_csv("vehicle_sales.csv")

df["Date"] = pd.to_datetime(df["Date"])


# --------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("🚗 Vehicle Analytics")
st.sidebar.caption("Dashboard Controls")

locations = st.sidebar.multiselect(
    "Select Location",
    sorted(df["Location"].unique()),
    default=sorted(df["Location"].unique())
)

models = st.sidebar.multiselect(
    "Select Vehicle Model",
    sorted(df["Model"].unique()),
    default=sorted(df["Model"].unique())
)


# --------------------------------
# 5. FILTER DATA
# --------------------------------

filtered_df = df[
    (df["Location"].isin(locations)) &
    (df["Model"].isin(models))
]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()


# --------------------------------
# 6. DASHBOARD TITLE
# --------------------------------

st.title("Vehicle Sales Dashboard")

st.caption(
    "Monitor vehicle sales performance and business insights"
)

st.divider()


# --------------------------------
# 7. CALCULATE KPI VALUES
# --------------------------------

total_revenue = filtered_df["Revenue"].sum()

total_units = filtered_df["Units"].sum()

average_revenue = filtered_df["Revenue"].mean()

top_model = (
    filtered_df.groupby("Model")["Revenue"]
    .sum()
    .idxmax()
)


# --------------------------------
# 8. DISPLAY KPI CARDS
# --------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "🚘 Vehicles Sold",
    f"{total_units:,}"
)

col3.metric(
    "📊 Average Revenue",
    f"₹{average_revenue:,.0f}"
)

col4.metric(
    "🏆 Top Vehicle Model",
    top_model
)


st.write("")


# --------------------------------
# 9. CHART THEME SETTINGS
# --------------------------------

chart_layout = dict(
    template="plotly_white",
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(
        color="#000000",
        family="Arial",
        size=13
    ),
    title_font=dict(
        color="#000000",
        size=18
    ),
    xaxis=dict(
        title_font=dict(color="#000000"),
        tickfont=dict(color="#000000"),
        showgrid=True,
        gridcolor="#E5E7EB"
    ),
    yaxis=dict(
        title_font=dict(color="#000000"),
        tickfont=dict(color="#000000"),
        showgrid=True,
        gridcolor="#E5E7EB"
    ),
    legend=dict(
        font=dict(color="#000000")
    ),
    margin=dict(l=20, r=20, t=50, b=20),
    height=380
)


# --------------------------------
# 10. REVENUE BY VEHICLE MODEL
# --------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Revenue by Vehicle Model")

    model_sales = (
        filtered_df.groupby("Model")["Revenue"]
        .sum()
        .reset_index()
    )

    fig1 = px.bar(
        model_sales,
        x="Model",
        y="Revenue",
        color="Model",
        title="Model-wise Revenue",
        text_auto=True
    )

    fig1.update_layout(**chart_layout)

    fig1.update_traces(
        textfont=dict(color="#000000")
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )


# --------------------------------
# 11. LOCATION-WISE REVENUE
# --------------------------------

with right:

    st.subheader("Location-wise Revenue")

    location_sales = (
        filtered_df.groupby("Location")["Revenue"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        location_sales,
        names="Location",
        values="Revenue",
        hole=0.5,
        title="Revenue Distribution"
    )

    fig2.update_layout(**chart_layout)

    fig2.update_traces(
        textfont=dict(color="#000000"),
        insidetextfont=dict(color="#000000"),
        outsidetextfont=dict(color="#000000")
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )


# --------------------------------
# 12. DAILY SALES TREND
# --------------------------------

st.subheader("Daily Sales Trend")

daily_sales = (
    filtered_df.groupby("Date")["Revenue"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    daily_sales,
    x="Date",
    y="Revenue",
    markers=True,
    title="Daily Revenue Performance"
)

fig3.update_layout(**chart_layout)

fig3.update_traces(
    line=dict(color="#2563EB", width=3),
    marker=dict(color="#2563EB", size=9)
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# --------------------------------
# 13. VEHICLE SALES DATA TABLE
# --------------------------------

st.subheader("Vehicle Sales Records")

st.dataframe(
    filtered_df.sort_values(
        "Date",
        ascending=False
    ),
    use_container_width=True,
    height=350,
    hide_index=True
)


# --------------------------------
# 14. FOOTER
# --------------------------------

st.divider()

st.caption(
    "Vehicle Analytics Dashboard | Built using Python, Pandas, Streamlit and Plotly"
)
