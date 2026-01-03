import sqlite3
import pandas as pd

# ===============================
# Configuration
# ===============================
DB_PATH = "../data/sensor_readings.sqlite"

# ===============================
# Load clean data from SQLite VIEW
# ===============================
conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    dht22_temperature_c,
    dht22_humidity_percent,
    bmp280_temperature_c,
    bmp280_pressure_hpa
FROM sensor_readings_clean
"""

df = pd.read_sql_query(query, conn)
conn.close()

# ===============================
# Descriptive Statistics
# ===============================
print("=== DHT22 Temperature (°C) ===")
print(df["dht22_temperature_c"].describe())

print("\n=== DHT22 Humidity (%) ===")
print(df["dht22_humidity_percent"].describe())

print("\n=== BMP280 Temperature (°C) ===")
print(df["bmp280_temperature_c"].describe())

print("\n=== BMP280 Pressure (hPa) ===")
print(df["bmp280_pressure_hpa"].describe())
