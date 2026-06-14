import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Air Quality Dashboard",
    layout="wide"
)

st.title("🌍 IoT Air Quality & Pollution Monitoring Dashboard")

file_path = "data/air_quality_logs.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🌫 AQI", latest["AQI"])

    with col2:
        st.metric(
            "🌡 Temperature",
            f"{latest['Temperature']} °C"
        )

    with col3:
        st.metric(
            "💧 Humidity",
            f"{latest['Humidity']} %"
        )

    st.subheader("Pollution Status")
    st.success(latest["Pollution_Status"])

    st.subheader("Alert")
    st.warning(latest["Alert"])

    st.subheader("AQI Trend")
    st.line_chart(df["AQI"])

    st.subheader("Temperature & Humidity")
    st.line_chart(
        df[["Temperature", "Humidity"]]
    )

    st.subheader("Recent Data")
    st.dataframe(df.tail(10))

else:
    st.warning(
        "No data found. Run air_quality_monitor.py first."
    )