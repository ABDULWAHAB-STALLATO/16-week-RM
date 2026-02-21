import requests
import csv
import argparse
from datetime import datetime

# ----------------------------
# City → Coordinates mapping
# ----------------------------
CITY_COORDS = {
    "lahore": (31.5204, 74.3587),
    "karachi": (24.8607, 67.0011),
    "islamabad": (33.6844, 73.0479),
    "philly": (39.9526, -75.1652),
    "newyork": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "amsterdam": (52.3676, 4.9041),
    "paris": (48.8566, 2.3522),
    "fairymeadows": (35.3960, 74.5961),
    "random1":(0.0000, 0.0000),
    "random2":(10.0000, 10.0000),
    "random3":(45.2655,72.1654)
    
}

# ----------------------------
# Fetch Weather Function
# ----------------------------
def fetch_weather(city: str, units: str = "metric"):

    city_lower = city.lower().strip().replace(" ", "")

    if city_lower not in CITY_COORDS:
        raise ValueError("City not supported")

    lat, lon = CITY_COORDS[city_lower]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        current = data.get("current_weather", {})

        temperature = current.get("temperature")
        windspeed = current.get("windspeed")
        time = current.get("time")

        return {
            "city": city,
            "temperature": temperature,
            "humidity": windspeed,
            "time": time
        }

    except requests.exceptions.RequestException as e:
        print("Error fetching weather:", e)
        return None


# ----------------------------
# Save to CSV
# ----------------------------
def save_to_csv(data, filename="weather.csv"):

    file_exists = False
    try:
        with open(filename, "r"):
            file_exists = True
    except FileNotFoundError:
        pass

    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["city", "temperature", "humidity", "time"])

        writer.writerow([
            data["city"],
            data["temperature"],
            data["humidity"],
            data["time"]
        ])


# ----------------------------
# Main
# ----------------------------
def main():

    parser = argparse.ArgumentParser(description="Weather API Fetcher")

    parser.add_argument("--city", required=True, help="City name")
    parser.add_argument("--units", default="metric", help="Units system")

    args = parser.parse_args()

    weather_data = fetch_weather(args.city, args.units)

    if weather_data:
        save_to_csv(weather_data)
        print("Weather data saved successfully!")


if __name__ == "__main__":
    main()
