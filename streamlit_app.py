import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
from pathlib import Path

st.set_page_config(
    page_title="Comparative Weather Dashboard",
    layout="wide"
)

DB_PATH = Path(__file__).resolve().parent / "weather.db"

if not DB_PATH.exists():
    st.error("Database not found. Run create_database.py first.")
    st.stop()

conn = sqlite3.connect(DB_PATH)

try:
    df = pd.read_sql_query(
        "SELECT * FROM clean_weather", conn
    )
finally:
    conn.close()

df["date"] = pd.to_datetime(df["date"])

st.title("Comparative Weather Dashboard")

st.write(
    "Explore and compare weather forecasts in Manchester, "
    "Chicago, and Hamilton, New York."
)

st.caption(
    "Source: Time and Date. Forecast data, not live weather "
    "or historical observations."
)

st.sidebar.header("Filter Options")

cities = sorted(df["city"].unique())

selected_cities = st.sidebar.multiselect(
    "Selected Cities",
    cities,
    default=cities
)

selected_dates = st.sidebar.date_input(
    "Select Forecast Data Range",
    value=(df["date"].min().date(), df["date"].max().date()),
    min_value=df["date"].min().date(),
    max_value=df["date"].max().date()
)

if len(selected_dates) != 2:
    st.info("Please select a start and end date.")
    st.stop()

start_date, end_date = selected_dates

filtered_df = df[
    (df["city"].isin(selected_cities)) &
    (df["date"] >= pd.Timestamp(start_date)) &
    (df["date"] <= pd.Timestamp(end_date))
].copy()

if filtered_df.empty:
    st.warning("No data matches your selected filters.")
    st.stop()

filtered_df = filtered_df.sort_values(["city", "date"])

col1, col2, col3 = st.columns(3)

col1.metric("Forecast Records", len(filtered_df))

col2.metric("Cities", filtered_df["city"].nunique())

col3.metric(
    "Average Temperature",
    f"{filtered_df['average_temp_c'].mean():.1f} °C"
)

st.subheader("1. Daily Temperature Trends")

fig1 = px.line(
    filtered_df,
    x="date",
    y="average_temp_c",
    color="city",
    markers=True,
    labels={
        "date": "Forecast Date",
        "average_temp_c": "Average Temperature (°C)",
        "city": "City"
    }
)

st.plotly_chart(fig1)

st.write(
    "This line chart compares how forecast temperatures "
    "change over time across the selected cities."
)

summary = filtered_df.groupby("city", as_index=False).agg(
    average_high=("high_temp_c", "mean"),
    average_low=("low_temp_c", "mean"),
    average_humidity=("humidity", "mean"),
    average_wind_speed=("wind_speed", "mean")
)

st.subheader("2. Average High and Low Temperatures")

fig2 = px.bar(
    summary,
    x="city",
    y=["average_high", "average_low"],
    barmode="group",
    labels={
        "city": "City",
        "value": "Temperature (°C)",
        "variable": "Temperature Type"
    }
)

st.plotly_chart(fig2)

st.write(
    "This grouped bar chart compares average high and "
    "low forecast temperatures by city."
)

st.subheader("3. Daily Chance of Precipitation")

fig3 = px.line(
    filtered_df,
    x="date",
    y="precipitation_chance",
    color="city",
    markers=True,
    labels={
        "date": "Forecast Date",
        "precipitation_chance": "Precipitation Chance (%)",
        "city": "City"
    }
)

fig3.update_yaxes(range=[0, 100])

st.plotly_chart(fig3)

st.write(
    "This visualization compares the likelihood of "
    "precipitation throughout the forecast period."
)

st.subheader("4. Humidity and Wind Speed")

fig4 = px.scatter(
    filtered_df,
    x="humidity",
    y="wind_speed",
    color="city",
    hover_data=["date", "condition"],
    labels={
        "humidity": "Humidity (%)",
        "wind_speed": "Wind Speed (mph)",
        "city": "City"
    }
)

st.plotly_chart(fig4)

st.write(
    "This scatter plot explores the relationship "
    "between humidity and wind speed."
)

st.subheader("Weather Forecast Data")

st.dataframe(filtered_df, hide_index=True)

st.subheader("Project Limitations")

st.write(
    "This dataset contains a limited forecast period "
    "for three cities. Forecasts may change and do not "
    "represent actual weather conditions "
    "or long term climate patterns."
)