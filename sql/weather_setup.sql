CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(50) NOT NULL,
    time TIMESTAMP NOT NULL,
    temperature_status VARCHAR(20),
    temperature NUMERIC(5,2),
    humidity NUMERIC(5,2),
    wind_speed NUMERIC(5,2)
);
CREATE UNIQUE INDEX IF NOT EXISTS unique_city_time
ON weather_data (city, time);