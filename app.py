
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="India Weather Data Analysis",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ India Weather Data Analysis")
st.markdown(
    "Explore historical temperature data from 1901 to 2017."
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv("dataset/weather.csv")

    # Remove unwanted index column
    df = df.loc[
        :,
        ~df.columns.str.contains("^Unnamed")
    ]

    months = [
        "JAN", "FEB", "MAR", "APR",
        "MAY", "JUN", "JUL", "AUG",
        "SEP", "OCT", "NOV", "DEC"
    ]

    # Convert columns to numeric
    df["YEAR"] = pd.to_numeric(
        df["YEAR"], errors="coerce"
    )

    for month in months:
        df[month] = pd.to_numeric(
            df[month], errors="coerce"
        )

    df = df.dropna(subset=["YEAR"])

    # Calculate annual average
    df["ANNUAL_AVG"] = df[months].mean(axis=1)

    return df, months


try:
    df, months = load_data()

except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()


if df.empty:
    st.error("The dataset is empty.")
    st.stop()


# ==========================================
# 3. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("⚙️ Dashboard Filters")

years = sorted(df["YEAR"].astype(int).unique())

start_year = st.sidebar.selectbox(
    "Starting Year",
    years,
    index=0
)

end_year = st.sidebar.selectbox(
    "Ending Year",
    years,
    index=len(years) - 1
)

if start_year > end_year:

    st.sidebar.error(
        "Starting year cannot be greater than ending year."
    )

    st.stop()


# Filter dataset
filtered_df = df[
    (df["YEAR"] >= start_year) &
    (df["YEAR"] <= end_year)
].copy()

if filtered_df.empty:
    st.warning("No data available for this year range.")
    st.stop()


st.sidebar.success(
    f"Selected: {start_year} - {end_year}"
)


# ==========================================
# 4. SUMMARY METRICS
# ==========================================

st.subheader("📊 Weather Summary")

average_temperature = filtered_df[
    "ANNUAL_AVG"
].mean()

maximum_temperature = filtered_df[
    months
].max().max()

minimum_temperature = filtered_df[
    months
].min().min()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Temperature",
    f"{average_temperature:.2f} °C"
)

col2.metric(
    "Maximum Temperature",
    f"{maximum_temperature:.2f} °C"
)

col3.metric(
    "Minimum Temperature",
    f"{minimum_temperature:.2f} °C"
)


# ==========================================
# 5. HOTTEST AND COLDEST MONTH
# ==========================================

st.divider()

st.subheader("🔥 Monthly Temperature Insights")

monthly_avg = filtered_df[months].mean()

hottest_month = monthly_avg.idxmax()
coldest_month = monthly_avg.idxmin()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "🔥 Hottest Month",
        hottest_month,
        f"{monthly_avg.max():.2f} °C"
    )

with col2:
    st.metric(
        "❄️ Coldest Month",
        coldest_month,
        f"{monthly_avg.min():.2f} °C"
    )


# ==========================================
# 6. ANNUAL TEMPERATURE TREND
# ==========================================

st.divider()

st.subheader("📈 Annual Temperature Trend")

fig = px.line(
    filtered_df,
    x="YEAR",
    y="ANNUAL_AVG",
    markers=True,
    title="Annual Average Temperature",
    labels={
        "YEAR": "Year",
        "ANNUAL_AVG": "Temperature (°C)"
    }
)

fig.update_layout(
    template="plotly_white",
    hovermode="x unified"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 7. MONTHLY TEMPERATURE BAR CHART
# ==========================================

st.divider()

st.subheader("📊 Monthly Average Temperature")

monthly_data = monthly_avg.reset_index()

monthly_data.columns = [
    "Month",
    "Temperature"
]

fig = px.bar(
    monthly_data,
    x="Month",
    y="Temperature",
    color="Temperature",
    title="Average Temperature by Month",
    color_continuous_scale="RdYlBu_r",
    labels={
        "Temperature": "Temperature (°C)"
    }
)

fig.update_layout(
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 8. INTERACTIVE HEATMAP
# ==========================================

st.divider()

st.subheader("🌡️ Historical Temperature Heatmap")

heatmap_data = filtered_df.set_index(
    "YEAR"
)[months]

fig = px.imshow(
    heatmap_data,
    x=months,
    y=heatmap_data.index,
    color_continuous_scale="RdYlBu_r",
    aspect="auto",
    title="Monthly Temperature Heatmap",
    labels={
        "x": "Month",
        "y": "Year",
        "color": "Temperature (°C)"
    }
)

fig.update_layout(
    template="plotly_white",
    height=700
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 9. MONTHLY TEMPERATURE COMPARISON
# ==========================================

st.divider()

st.subheader("📉 Monthly Temperature Comparison")

fig = go.Figure()

for month in months:

    fig.add_trace(
        go.Scatter(
            x=filtered_df["YEAR"],
            y=filtered_df[month],
            mode="lines",
            name=month
        )
    )

fig.update_layout(
    title="Temperature Trends for All Months",
    xaxis_title="Year",
    yaxis_title="Temperature (°C)",
    hovermode="x unified",
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 10. CHOOSE MONTHS TO COMPARE
# ==========================================

st.divider()

st.subheader("📅 Select Months to Compare")

selected_months = st.multiselect(
    "Choose months",
    months,
    default=["JAN", "JUN", "DEC"]
)

if selected_months:

    fig = go.Figure()

    for month in selected_months:

        fig.add_trace(
            go.Scatter(
                x=filtered_df["YEAR"],
                y=filtered_df[month],
                mode="lines+markers",
                name=month
            )
        )

    fig.update_layout(
        title="Selected Monthly Temperature Trends",
        xaxis_title="Year",
        yaxis_title="Temperature (°C)",
        hovermode="x unified",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.info("Please select at least one month.")


# ==========================================
# 11. SELECTED YEAR MONTHLY CHART
# ==========================================

st.divider()

st.subheader("📆 Monthly Temperature for a Selected Year")

selected_year = st.selectbox(
    "Choose a year",
    sorted(filtered_df["YEAR"].astype(int).unique())
)

year_data = filtered_df[
    filtered_df["YEAR"] == selected_year
].iloc[0]

year_monthly_data = pd.DataFrame({
    "Month": months,
    "Temperature": [
        year_data[month] for month in months
    ]
})

fig = px.bar(
    year_monthly_data,
    x="Month",
    y="Temperature",
    color="Temperature",
    title=f"Monthly Temperature - {selected_year}",
    color_continuous_scale="RdYlBu_r"
)

fig.update_layout(
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 12. CHOOSE CHART TYPE
# ==========================================

st.divider()

st.subheader("📊 Custom Temperature Visualization")

chart_type = st.selectbox(
    "Select Chart Type",
    ["Line Chart", "Bar Chart", "Scatter Chart"]
)

custom_month = st.selectbox(
    "Select Month",
    months
)

if chart_type == "Line Chart":

    fig = px.line(
        filtered_df,
        x="YEAR",
        y=custom_month,
        markers=True,
        title=f"{custom_month} Temperature Trend"
    )

elif chart_type == "Bar Chart":

    fig = px.bar(
        filtered_df,
        x="YEAR",
        y=custom_month,
        title=f"{custom_month} Temperature"
    )

else:

    fig = px.scatter(
        filtered_df,
        x="YEAR",
        y=custom_month,
        title=f"{custom_month} Temperature"
    )

fig.update_layout(
    template="plotly_white",
    xaxis_title="Year",
    yaxis_title="Temperature (°C)"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 13. DISPLAY FILTERED DATASET
# ==========================================

st.divider()

st.subheader("📋 Filtered Weather Dataset")

st.write(
    f"Total Records: {len(filtered_df)}"
)

st.dataframe(
    filtered_df,
    use_container_width=True
)


# ==========================================
# 14. DOWNLOAD FILTERED CSV
# ==========================================

st.divider()

st.subheader("📥 Download Filtered Dataset")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download CSV",
    data=csv_data,
    file_name=f"weather_{start_year}_{end_year}.csv",
    mime="text/csv"
)


# ==========================================
# 15. FOOTER
# ==========================================

st.divider()

st.success(
    "Weather Data Analysis Dashboard Loaded Successfully!"
)

st.caption(
    "Built using Python, Pandas, Streamlit and Plotly."
)
