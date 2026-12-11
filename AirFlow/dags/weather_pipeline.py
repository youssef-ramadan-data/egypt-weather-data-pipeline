# from datetime import datetime

# from airflow.sdk import DAG
# from airflow.providers.standard.operators.bash import BashOperator


# with DAG(
#     dag_id="egypt_weather_pipeline",
#     start_date=datetime(2026, 12, 1),
#     schedule="0 8 * * *",
#     catchup=False,
#     tags=["weather", "ETL"],
# ) as dag:

#     run_weather_etl = BashOperator(
#         task_id="run_weather_etl",
#         bash_command="python /opt/airflow/src/weather_etl.py",
#     )
from datetime import datetime
import pendulum
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
with DAG(
    dag_id="egypt_weather_pipeline",
    start_date=pendulum.datetime(2026, 12, 1, tz="Africa/Cairo"),
    schedule="0 8 * * *",
    catchup=False,
    tags=["weather", "ETL"],
 ) as dag:

     run_weather_etl = BashOperator(
        task_id="run_weather_etl",
        bash_command="python /opt/airflow/src/weather_etl.py",
     )