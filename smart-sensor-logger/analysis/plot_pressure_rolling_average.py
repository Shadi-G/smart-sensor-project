import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# Configuration
# =========================
DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/pressure_rolling_average.png"
WINDOW_SIZE = 30

# =========================
# Load data from SQLite VIEW
# =========================
conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    timestamp_utc,
    bmp280_pressure_hpa
FROM sensor_readings_clean
ORDER BY timestamp_utc
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Convert timestamp
df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"])

# =========================
# Rolling average
# =========================
df["pressure_rolling"] = (
    df["bmp280_pressure_hpa"]
    .rolling(window=WINDOW_SIZE, min_periods=1)
    .mean()
)

# =========================
# Plot
# =========================
plt.figure(figsize=(12, 6))

# Raw pressure
plt.plot(
    df["timestamp_utc"],
    df["bmp280_pressure_hpa"],
    alpha=0.4,
    label="Pressure Raw"
)

# Rolling average
plt.plot(
    df["timestamp_utc"],
    df["pressure_rolling"],
    linewidth=2,
    label=f"Pressure Rolling Avg ({WINDOW_SIZE})"
)

plt.xlabel("Time (UTC)")
plt.ylabel("Pressure (hPa)")
plt.title("Pressure Trend with Rolling Average (BMP280)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(PLOT_PATH)
plt.close()

print(f"Saved plot to: {PLOT_PATH}")
