from database import insert_weather_record
import requests
import json
import logging

url = "https://api.open-meteo.com/v1/forecast"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def fetch_weather(city, coordinates):

    params = {
        "latitude": coordinates["latitude"],
        "longitude": coordinates["longitude"],
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch data for {city}: {e}")
        return None


def validate_weather(data, city):

    temperature = data["current"]["temperature_2m"]

    if not isinstance(temperature, (int, float)):
        logging.warning(f"Invalid temperature for {city}")
        return False

    humidity = data["current"]["relative_humidity_2m"]

    if not isinstance(humidity, (int, float)) or not 0 <= humidity <= 100:
        logging.warning(f"Invalid humidity for {city}")
        return False

    wind_speed = data["current"]["wind_speed_10m"]

    if not isinstance(wind_speed, (int, float)) or wind_speed < 0:
        logging.warning(f"Invalid wind speed for {city}")
        return False

    return True


def get_temperature_status(temperature):

    if temperature < 15:
        return "Cold"

    elif temperature < 30:
        return "Moderate"

    else:
        return "Hot"


def create_weather_record(city, data):

    temperature = data["current"]["temperature_2m"]
    humidity = data["current"]["relative_humidity_2m"]
    wind_speed = data["current"]["wind_speed_10m"]
    time = data["current"]["time"]

    temperature_status = get_temperature_status(temperature)

    record = {
        "city": city,
        "time": time,
        "temperature_status": temperature_status,
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed
    }

    return record


cities = {
    "Cairo": {"latitude": 30.0444, "longitude": 31.2357},
    "Alexandria": {"latitude": 31.2001, "longitude": 29.9187},
    "Asyut": {"latitude": 27.1809, "longitude": 31.1837},
    "Luxor": {"latitude": 25.6872, "longitude": 32.6396}
}


weather_records = []

for city, coordinates in cities.items():

    logging.info(f"Fetching weather data for {city}")

    data = fetch_weather(city, coordinates)

    if data is None:
        continue

    if not validate_weather(data, city):
        continue

    record = create_weather_record(city, data)

    is_duplicate = any(
        existing_record["city"] == record["city"]
        and existing_record["time"] == record["time"]
        for existing_record in weather_records
    )

    if is_duplicate:
        logging.warning(f"Duplicate record skipped: {city}")
        continue

    weather_records.append(record)
    inserted = insert_weather_record(record)

    if inserted:
        logging.info(f"Weather data inserted into PostgreSQL for {city}")
    else:
        logging.info(f"Duplicate record skipped in PostgreSQL for {city}")

logging.info("All Weather Records:")
print(weather_records)

with open("weather_data.json", "w") as file:
    json.dump(weather_records, file, indent=4)

logging.info("Weather data saved successfully to weather_data.json")
logging.info("Weather ETL pipeline completed successfully")
