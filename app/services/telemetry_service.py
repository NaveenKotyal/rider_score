import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://internalapi.e3techworld.com/bike-unified"

TOKEN = os.getenv("BEARER_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/json"
}


def safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def fetch_vehicle_data(imei: str):

    url = f"{API_URL}?imei={imei}&type=latest"

    try:

        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            print("API request failed:", response.status_code, response.text)
            return None

        data = response.json()

        telemetry = {

            "IMEI": data.get("IMEI"),
            "timestamp": data.get("timestamp"),

            "Ignition_Switch": data.get("Ignition_Switch"),
            "ODOTotalDistance": safe_float(data.get("ODOTotalDistance")),

            "Acc_X": safe_float(data.get("Acc_X")),
            "Acc_Y": safe_float(data.get("Acc_Y")),
            "Acc_Z": safe_float(data.get("Acc_Z")),

            "Gyro_X": safe_float(data.get("Gyro_X")),
            "Gyro_Y": safe_float(data.get("Gyro_Y")),
            "Gyro_Z": safe_float(data.get("Gyro_Z")),

            "latitude": data.get("latitude"),
            "longitude": data.get("longitude")
        }

        return telemetry

    except Exception as e:

        print("API request error:", e)

        return None