import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# ======================
# Configuration
# ======================
DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/temps_compare.png"

# ======================
# Load data from SQLite VIEW
# ======================
conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    timestamp_utc,
    dht22_temperature_c,
    bmp280_temperature_c
FROM sensor_readings_clean
ORDER BY timestamp_utc
"""

df = pd.read_sql_query(query, conn)
conn.close()

df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"])

# ======================
# Plot
# ======================
plt.figure(figsize=(12, 6))
plt.plot(df["timestamp_utc"], df["dht22_temperature_c"], label="DHT22")
plt.plot(df["timestamp_utc"], df["bmp280_temperature_c"], label="BMP280")

plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("Temperature Comparison (DHT22 vs BMP280)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(PLOT_PATH)
print(f"Saved plot to: {PLOT_PATH}")
