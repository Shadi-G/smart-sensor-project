import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# Configuration
# =========================
DB_PATH = "../data/sensor_readings.sqlite"
PLOT_PATH = "../plots/humidity_rolling_average.png"
WINDOW = 30

# =========================
# Load data from SQLite VIEW
# =========================
conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    timestamp_utc,
    dht22_humidity_percent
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
df["humidity_rolling"] = (
    df["dht22_humidity_percent"]
    .rolling(window=WINDOW, min_periods=1)
    .mean()
)

# =========================
# Plot
# =========================
plt.figure(figsize=(12, 6))

plt.plot(
    df["timestamp_utc"],
    df["dht22_humidity_percent"],
    label="Humidity Raw",
    alpha=0.4
)

plt.plot(
    df["timestamp_utc"],
    df["humidity_rolling"],
    label=f"Humidity Rolling Avg ({WINDOW})",
    linewidth=2
)

plt.title("Humidity Trend with Rolling Average (DHT22)")
plt.xlabel("Time (UTC)")
plt.ylabel("Humidity (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(PLOT_PATH)
plt.close()

print(f"Saved plot to: {PLOT_PATH}")
