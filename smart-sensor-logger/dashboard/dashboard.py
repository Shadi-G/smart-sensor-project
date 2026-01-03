import os
import sqlite3
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="Smart Sensor Dashboard",
    layout="wide"
)

st.title("🌡️ Smart Sensor Dashboard")
st.write("Data collected from Raspberry Pi using DHT22 and BMP280 sensors.")

# -----------------------------
# Load data from SQLite
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "sensor_readings.sqlite")

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)
    query = """
    SELECT
        timestamp_utc,
        dht22_temperature_c,
        dht22_humidity_percent,
        bmp280_temperature_c,
        bmp280_pressure_hpa
    FROM sensor_readings_clean
    ORDER BY timestamp_utc
    """
    df = pd.read_sql_query(query, conn)
    conn.close()

    df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"])
    return df

df = load_data()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Options")

show_temp = st.sidebar.checkbox("Show Temperature", True)
show_humidity = st.sidebar.checkbox("Show Humidity", True)
show_pressure = st.sidebar.checkbox("Show Pressure", True)
show_diff = st.sidebar.checkbox("Show Sensor Comparison", True)

# -----------------------------
# Overview
# -----------------------------
st.subheader("📊 Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Total readings", len(df))
col2.metric("Start time", df["timestamp_utc"].min().strftime("%Y-%m-%d %H:%M"))
col3.metric("End time", df["timestamp_utc"].max().strftime("%Y-%m-%d %H:%M"))

st.divider()

# -----------------------------
# Temperature
# -----------------------------
if show_temp:
    st.subheader("🌡️ Temperature (°C)")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["timestamp_utc"], df["dht22_temperature_c"], label="DHT22")
    ax.plot(df["timestamp_utc"], df["bmp280_temperature_c"], label="BMP280")
    ax.set_xlabel("Time")
    ax.set_ylabel("Temperature (°C)")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

# -----------------------------
# Humidity
# -----------------------------
if show_humidity:
    st.subheader("💧 Humidity (%) – DHT22")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["timestamp_utc"], df["dht22_humidity_percent"], color="tab:blue")
    ax.set_xlabel("Time")
    ax.set_ylabel("Humidity (%)")
    ax.grid(True)

    st.pyplot(fig)

# -----------------------------
# Pressure
# -----------------------------
if show_pressure:
    st.subheader("🌬️ Pressure (hPa) – BMP280")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["timestamp_utc"], df["bmp280_pressure_hpa"], color="tab:green")
    ax.set_xlabel("Time")
    ax.set_ylabel("Pressure (hPa)")
    ax.grid(True)

    st.pyplot(fig)

# -----------------------------
# Sensor comparison
# -----------------------------
if show_diff:
    st.subheader("🔍 Temperature Difference (DHT22 − BMP280)")

    df["temp_diff"] = df["dht22_temperature_c"] - df["bmp280_temperature_c"]

    col1, col2 = st.columns(2)
    col1.metric("Mean difference (°C)", f"{df['temp_diff'].mean():.2f}")
    col2.metric("Std deviation (°C)", f"{df['temp_diff'].std():.2f}")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["timestamp_utc"], df["temp_diff"], label="Temperature Difference")
    ax.axhline(0, linestyle="--", color="gray")
    ax.set_xlabel("Time")
    ax.set_ylabel("Δ Temperature (°C)")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)
