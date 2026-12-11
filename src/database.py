import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()
def get_connection():

    connection = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "55432")),
        database="weather_db",
        user="admin",
        password=os.getenv("POSTGRES_PASSWORD")
    )

    return connection
def insert_weather_record(record):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO weather_data (
            city,
            time,
            temperature_status,
            temperature,
            humidity,
            wind_speed
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (city, time) DO NOTHING
    """

    values = (
        record["city"],
        record["time"],
        record["temperature_status"],
        record["temperature"],
        record["humidity"],
        record["wind_speed"]
    )

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount == 1:
        print(f"New record inserted for {record['city']}")
        result = True
    else:
        print(f"Duplicate record skipped for {record['city']}")
        result = False

    cursor.close()
    connection.close()

    return result