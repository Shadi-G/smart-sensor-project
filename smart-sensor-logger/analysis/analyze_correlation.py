import sqlite3
import pandas as pd

# =========================
# Configuration
# =========================
DB_PATH = "../data/sensor_readings.sqlite"

# =========================
# Load clean data from SQLite VIEW
# =========================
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

# =========================
# Correlation analysis
# =========================
correlation_matrix = df.corr()

print("=== CORRELATION MATRIX ===")
print(correlation_matrix.round(3))
