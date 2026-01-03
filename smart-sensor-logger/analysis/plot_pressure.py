import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/pressure_over_time.png"

conn = sqlite3.connect(DB_PATH)

query = """
SELECT timestamp_utc, bmp280_pressure_hpa
FROM sensor_readings_clean
ORDER BY timestamp_utc
"""

df = pd.read_sql_query(query, conn)
conn.close()

df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"])

plt.figure(figsize=(12, 6))
plt.plot(df["timestamp_utc"], df["bmp280_pressure_hpa"])
plt.xlabel("Time")
plt.ylabel("Pressure (hPa)")
plt.title("Atmospheric Pressure Over Time (BMP280)")
plt.grid(True)
plt.tight_layout()
plt.savefig(PLOT_PATH)

print(f"Saved plot to: {PLOT_PATH}")
