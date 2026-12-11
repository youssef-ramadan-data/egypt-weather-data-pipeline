# Egypt Weather Data Pipeline

An end-to-end Data Engineering project that collects, validates, transforms, and stores weather data for multiple cities across Egypt using Python, Open-Meteo API, PostgreSQL, and Apache Airflow.

## Project Overview

The project retrieves current weather information from the Open-Meteo API for four Egyptian cities:

- Cairo
- Alexandria
- Asyut
- Luxor

The collected data is validated, transformed, and stored in a PostgreSQL database. Apache Airflow is used to orchestrate the pipeline and automate its execution.

## Technologies Used

- **Python** – Data extraction, validation, and transformation.
- **Open-Meteo API** – Weather data source.
- **PostgreSQL** – Relational database for storing weather records.
- **Apache Airflow** – Workflow orchestration and scheduling.
- **Docker** – Containerized development environment.
- **Git & GitHub** – Version control and project hosting.

## Pipeline Workflow

1. **Data Extraction:** Fetch weather information from the Open-Meteo API for the selected Egyptian cities.
2. **Data Validation:** Check the retrieved data to ensure required weather values are available and valid.
3. **Data Transformation:** Organize the weather records and classify temperatures.
4. **Duplicate Handling:** Prevent duplicate records based on city and timestamp.
5. **Data Loading:** Insert validated records into PostgreSQL.
6. **Workflow Orchestration:** Use Apache Airflow to schedule and execute the ETL pipeline.

## Weather Data Fields

The pipeline collects and stores the following information:

| Field | Description |
|---|---|
| city | Egyptian city name |
| time | Weather observation timestamp |
| temperature | Temperature in Celsius |
| humidity | Relative humidity percentage |
| wind_speed | Wind speed |
| temperature_status | Temperature classification |

### Temperature Classification

- **Cold:** Temperature below 15°C.
- **Moderate:** Temperature from 15°C to below 30°C.
- **Hot:** Temperature of 30°C or above.

These thresholds are project-specific classifications.

## Database

The project uses PostgreSQL with a database named `weather_db` and a table named `weather_data`.

A unique constraint on the city and timestamp combination prevents duplicate weather records.

## Apache Airflow

The pipeline is orchestrated using an Airflow DAG:

- **DAG ID:** `egypt_weather_pipeline`
- **Schedule:** Daily at 08:00.
- **Timezone:** Africa/Cairo.
- **Catchup:** Disabled.

The DAG executes the Python ETL script automatically.

## Project Structure

```text
egypt-weather-data-pipeline/
│
├── AirFlow/
│   └── dags/
│       └── weather_pipeline.py
│
├── sql/
│   └── weather_setup.sql
│
├── src/
│   ├── weather_etl.py
│   └── database.py
│
├── .gitignore
├── weather_requirements.txt
└── README.md
```

## Setup and Configuration

### 1. Install Dependencies

```bash
pip install -r weather_requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
POSTGRES_PASSWORD=your_database_password
```

Configure the remaining PostgreSQL connection settings in `database.py` or your environment as required.

### 3. Prepare the Database

Create the `weather_db` database and execute the SQL script:

```text
sql/weather_setup.sql
```

### 4. Run the ETL Pipeline

```bash
python src/weather_etl.py
```

### 5. Run with Apache Airflow

Configure the Airflow environment to access the project files and PostgreSQL database, then enable the `egypt_weather_pipeline` DAG.

## Project Goals

This project demonstrates practical Data Engineering concepts, including:

- Working with REST APIs.
- Building ETL pipelines using Python.
- Data validation and transformation.
- Relational database integration.
- Duplicate prevention.
- Workflow orchestration using Apache Airflow.
- Version control using Git and GitHub.

## Author

Youssef Ramadan

**GitHub:** [youssef-ramadan-data](https://github.com/youssef-ramadan-data)

## Project Screenshots

### Airflow Pipeline
![Airflow Success](screenshots/airflow_success.png)

### PostgreSQL Database Results
![Database Results](screenshots/database_results.png)

### Python ETL Code
![Python ETL](screenshots/python_etl.png)