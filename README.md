# 🚀 Smart Sensor Logger & Analytics Dashboard (Raspberry Pi)

> A real-world data engineering project that collects, cleans, analyzes, and visualizes environmental sensor data using Python, SQLite, and Streamlit.

## Dashboard Preview
![Dashboard Preview](smart-sensor-logger/docs/screenshots/dashboard_preview.png)

A practical, portfolio-ready data project that analyzes real environmental sensor data and visualizes insights through an interactive dashboard.

This project focuses on **data analysis, data cleaning, and visualization**, using real measurements collected from sensors and stored 
in a local **SQLite** database.

> ⚠️ Sensor hardware logging code is intentionally excluded to keep the project easy to run and review.

---

## 📌 Project Overview

This project analyzes environmental data collected on a Raspberry Pi setup using two sensors:

- **DHT22** – Temperature & Humidity
- **BMP280** – Temperature & Atmospheric Pressure

The data is stored in an SQLite database, cleaned using SQL logic (via a database **VIEW**), analyzed with Python scripts, 
and visualized using a Streamlit dashboard.

📦 **The SQLite database is included to allow the project to run out-of-the-box.**

---

## 🧪 Data Pipeline

1. Sensor data is collected on a Raspberry Pi
2. Data is stored in an SQLite database
3. Invalid or extreme values are filtered (using a SQL VIEW)
4. Python scripts analyze the clean data
5. Results are visualized using plots and an interactive dashboard

---

## 🧩 Hardware Setup

Wiring photo (DHT22 + BMP280):

![Raspberry Pi + DHT22 + BMP280 wiring](smart-sensor-logger/docs/hardware/raspberry_pi_dht22_bmp280_wiring.jpg)

---

## 📂 Project Structure

```text
smart-sensor-project/
├── README.md
└── smart-sensor-logger/
    ├── analysis/
    │   ├── analyze_correlation.py
    │   ├── analyze_outliers.py
    │   ├── analyze_statistics.py
    │   ├── analyze_temperature_difference.py
    │   ├── plot_bmp280_temperature.py
    │   ├── plot_compare_temperatures.py
    │   ├── plot_dht22_temperature.py
    │   ├── plot_humidity.py
    │   ├── plot_humidity_rolling_average.py
    │   ├── plot_pressure.py
    │   ├── plot_pressure_rolling_average.py
    │   └── plot_temperature_rolling_average.py
    ├── dashboard/
    │   └── dashboard.py
    ├── data/
    │   └── sensor_readings.sqlite
    ├── docs/
    │   ├── hardware/
    │   │   └── raspberry_pi_dht22_bmp280_wiring.jpg
    │   └── screenshots/
    │       └── dashboard_preview.png
    ├── plots/
    │   ├── bmp280_temperature_over_time.png
    │   ├── dht22_temperature_over_time.png
    │   ├── humidity_over_time.png
    │   ├── humidity_rolling_average.png
    │   ├── pressure_over_time.png
    │   ├── pressure_rolling_average.png
    │   ├── temperature_difference_over_time.png
    │   ├── temperature_rolling_average.png
    │   └── temps_compare.png
    └── requirements.txt
```
---

📊 Dashboard Features

The dashboard is built using Streamlit and includes:

- Temperature over time (DHT22 & BMP280)

- Humidity over time (DHT22)

- Atmospheric pressure over time (BMP280)

- Sensor temperature comparison (same chart)

- Temperature difference analysis (DHT22 − BMP280)

- Summary statistics and quick insights

- Sidebar toggles/controls for interactive exploration

---

📈 Sensor Comparison (DHT22 vs BMP280)

A dedicated analysis evaluates the temperature difference between the two sensors over time and generates:

- Temperature difference statistics

- A plot showing how the difference changes across the dataset

Run it here:

- analysis/analyze_temperature_difference_sqlite.py

---

▶️ How to Run

1) Create and activate a virtual environment

```bash
cd smart-sensor-logger
python3 -m venv venv
source venv/bin/activate
```

2) Install dependencies

```bash
pip install -r requirements.txt
```

3) Run analysis scripts (optional)

Example:

```bash
python3 analysis/analyze_statistics.py
python3 analysis/plot_dht22_temperature.py
```

4) Run the dashboard

```bash
streamlit run dashboard/dashboard.py
```

Then open:

http://localhost:8501

---

🧰 Technologies Used

- Python

- Pandas

- SQLite

- Matplotlib

- Streamlit

---

🎯 Purpose

This project demonstrates:

- Real-world data workflow (database → cleaning → analysis → visualization)

- Data cleaning and validation

- Exploratory data analysis (EDA)

- Plot generation and dashboard development

- Sensor data comparison and consistency checks

This project was built as a portfolio project to demonstrate end-to-end data engineering and analysis skills using real-world IoT sensor data.

---

👤 Author

Built by Shadi Abdulkader
