# 🌍 IoT-Based Air Quality & Pollution Monitoring Dashboard

## 📌 Overview

This project is an IoT-based Air Quality Monitoring System that monitors air pollution levels in real time using simulated sensor values. It measures AQI (Air Quality Index), temperature, and humidity, generates alerts, stores logs, and visualizes data using a Streamlit dashboard.

The project is built using Python simulation and does not require real hardware or datasets.

---

## 🎯 Problem Statement

Air pollution is a major environmental issue affecting public health. Continuous monitoring helps authorities and individuals take preventive actions.

This project provides:

* Real-time air quality monitoring
* AQI classification
* Alert generation
* Data logging
* Dashboard visualization

---

## 🛠 Technologies Used

* Python
* Streamlit
* Pandas
* Matplotlib
* NumPy
* Git & GitHub

---

## 📡 IoT Concepts Used

* Sensor Simulation
* Real-Time Monitoring
* AQI Classification
* Alert Generation
* Dashboard Visualization
* Data Logging

---

## 📂 Project Structure

```text
Air_Quality_Pollution_Monitoring_Dashboard
│
├── code
│      air_quality_monitor.py
│
├── data
│      air_quality_logs.csv
│
├── ui
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ✨ Features

✅ AQI Simulation

✅ Temperature & Humidity Monitoring

✅ Pollution Classification

✅ Alert Generation

✅ CSV Logging

✅ Interactive Dashboard

---

## 🔄 Workflow

```text
Sensor Simulation
        ↓
AQI Calculation
        ↓
Threshold Check
        ↓
Alert Generation
        ↓
CSV Logging
        ↓
Dashboard Visualization
```

---

## 🌫 AQI Classification

| AQI Range | Status      |
| --------- | ----------- |
| 0–50      | Good 🟢     |
| 51–100    | Moderate 🟡 |
| 101–200   | Poor 🔴     |
| >200      | Hazardous ⚫ |

---

## 🚀 Installation

```bash
git clone https://github.com/YOUR_USERNAME/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## ▶ Run the Project

### Start Sensor Simulation

```bash
cd code
python air_quality_monitor.py
```

### Start Dashboard

Open another terminal:

```bash
streamlit run main.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

## 📊 Sample Output

```text
AQI           : 145
Temperature   : 32 °C
Humidity      : 68 %
Status        : Poor 🔴
Alert         : Wear Mask
```

---

## 📁 Data Logging

Logs are automatically saved in:

```text
data/air_quality_logs.csv
```

No external dataset is required.

---

## 📷 Screenshots to Add

Store screenshots inside the `ui/` folder:

* Dashboard Screenshot
* AQI Graph Screenshot
* Alert Screenshot
* CSV Log Screenshot
* GitHub Repository Screenshot

---

## 🌍 Real-World Applications

* Smart Cities
* Environmental Monitoring
* Industrial Pollution Control
* Hospitals
* Schools and Colleges
* Smart Homes

---

## 🔮 Future Improvements

* ESP32 Integration
* MQTT Support
* Blynk Dashboard
* ThingSpeak Integration
* SMS Alerts
* AI-Based Pollution Prediction

---

## 📚 Learning Outcomes

Through this project, I learned:

* IoT Concepts
* Dashboard Development
* Data Logging
* AQI Classification
* Git & GitHub

---

## 👨‍💻 Author

**Neethu**

IoT | Python | Air Quality Monitoring | Smart Systems

---

⭐ If you like this project, give it a star!
