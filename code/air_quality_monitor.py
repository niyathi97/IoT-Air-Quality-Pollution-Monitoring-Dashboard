import random
import time
import pandas as pd
from datetime import datetime
import os

# CSV file path
file_path = "../data/air_quality_logs.csv"

# Create CSV if it doesn't exist
if not os.path.exists(file_path):
    df = pd.DataFrame(columns=[
        "Timestamp",
        "AQI",
        "Temperature",
        "Humidity",
        "Pollution_Status",
        "Alert"
    ])
    df.to_csv(file_path, index=False)

while True:

    # Generate virtual sensor values
    aqi = random.randint(0, 300)
    temperature = random.randint(20, 40)
    humidity = random.randint(30, 90)

    # AQI Classification
    if aqi <= 50:
        status = "Good 🟢"
        alert = "Safe"
    elif aqi <= 100:
        status = "Moderate 🟡"
        alert = "Be Careful"
    elif aqi <= 200:
        status = "Poor 🔴"
        alert = "Wear Mask"
    else:
        status = "Hazardous ⚫"
        alert = "Emergency"

    # Display Output
    print("\n===== Air Quality Monitoring System =====")
    print(f"AQI           : {aqi}")
    print(f"Temperature   : {temperature} °C")
    print(f"Humidity      : {humidity} %")
    print(f"Status        : {status}")
    print(f"Alert         : {alert}")

    # Save data
    data = {
        "Timestamp": datetime.now(),
        "AQI": aqi,
        "Temperature": temperature,
        "Humidity": humidity,
        "Pollution_Status": status,
        "Alert": alert
    }

    pd.DataFrame([data]).to_csv(
        file_path,
        mode="a",
        header=False,
        index=False
    )

    time.sleep(5)