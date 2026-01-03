import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/dht22_temperature_over_time.png"

conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    timestamp_utc,
    dht22_temperature_c
FROM sensor_readings_clean
ORDER BY timestamp_utc
"""

df = pd.read_sql_query(query, conn)
conn.close()

df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"])

plt.figure(figsize=(12, 5))
plt.plot(df["timestamp_utc"], df["dht22_temperature_c"], label="DHT22 Temperature")

plt.xlabel("Time (UTC)")
plt.ylabel("Temperature (°C)")
plt.title("DHT22 Temperature Over Time")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(PLOT_PATH)
plt.close()

print(f"Saved plot to: {PLOT_PATH}")
