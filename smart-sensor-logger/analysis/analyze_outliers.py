import sqlite3
import pandas as pd

# =========================
# Configuration
# =========================
DB_PATH = "../data/sensor_readings.sqlite"

# =========================
# Load cleaned data from SQLite VIEW
# =========================
conn = sqlite3.connect(DB_PATH)
query = "SELECT * FROM sensor_readings_clean"
df = pd.read_sql_query(query, conn)
conn.close()

print("===== OUTLIER ANALYSIS =====\n")

# --- Temperature outliers (DHT22) ---
dht22_temp_outliers = df[
    (df["dht22_temperature_c"] < 10) |
    (df["dht22_temperature_c"] > 40)
]

print("DHT22 temperature outliers:", len(dht22_temp_outliers))

# --- Temperature outliers (BMP280) ---
bmp280_temp_outliers = df[
    (df["bmp280_temperature_c"] < 10) |
    (df["bmp280_temperature_c"] > 40)
]

print("BMP280 temperature outliers:", len(bmp280_temp_outliers))

# --- Humidity outliers ---
humidity_outliers = df[
    (df["dht22_humidity_percent"] < 0) |
    (df["dht22_humidity_percent"] > 100)
]

print("Humidity outliers:", len(humidity_outliers))

# --- Pressure outliers ---
pressure_outliers = df[
    (df["bmp280_pressure_hpa"] < 900) |
    (df["bmp280_pressure_hpa"] > 1100)
]

print("Pressure outliers:", len(pressure_outliers))

print("\nOutlier analysis completed.")
