import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/temperature_rolling_average.png"
WINDOW = 30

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

df["dht22_smooth"] = df["dht22_temperature_c"].rolling(WINDOW, min_periods=1).mean()
df["bmp280_smooth"] = df["bmp280_temperature_c"].rolling(WINDOW, min_periods=1).mean()

plt.figure(figsize=(12, 6))

plt.plot(df["timestamp_utc"], df["dht22_temperature_c"], alpha=0.3, label="DHT22 Raw")
plt.plot(df["timestamp_utc"], df["bmp280_temperature_c"], alpha=0.3, label="BMP280 Raw")

plt.plot(df["timestamp_utc"], df["dht22_smooth"], linewidth=2, label="DHT22 Rolling Avg")
plt.plot(df["timestamp_utc"], df["bmp280_smooth"], linewidth=2, label="BMP280 Rolling Avg")

plt.title("Temperature Trend with Rolling Average")
plt.xlabel("Time (UTC)")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(PLOT_PATH)
plt.close()

print(f"Saved plot to: {PLOT_PATH}")
