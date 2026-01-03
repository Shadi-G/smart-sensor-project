import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# Configuration
# =========================
DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/temperature_difference_over_time.png"

# =========================
# Load data from SQLite VIEW
# =========================
conn = sqlite3.connect(DB_PATH)

# =========================
# This query reads from a SQLite VIEW (sensor_readings_clean)
# which contains cleaned and filtered sensor data.
# =========================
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

# =========================
# Analysis
# =========================
df["temp_diff"] = df["dht22_temperature_c"] - df["bmp280_temperature_c"]

mean_diff = df["temp_diff"].mean()
std_diff = df["temp_diff"].std()
samples = len(df)

print("\nTemperature Difference Statistics")
print("=" * 35)
print(f"Mean difference : {mean_diff:.2f} °C")
print(f"Std deviation  : {std_diff:.2f} °C")
print(f"Samples        : {samples}")

# =========================
# Plot
# =========================
plt.figure(figsize=(12, 6))
plt.plot(df["timestamp_utc"], df["temp_diff"], label="DHT22 - BMP280")
plt.axhline(0, linestyle="--", linewidth=1)
plt.xlabel("Time")
plt.ylabel("Temperature Difference (°C)")
plt.title("Temperature Difference Between Sensors (SQLite Clean Data)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(PLOT_PATH)

print(f"\nSaved plot to: {PLOT_PATH}")
