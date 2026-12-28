"""Airflow DAG: daily ETL pipeline (review project; requires Airflow to run)."""
from datetime import datetime, timedelta
try:
    from airflow import DAG
    from airflow.operators.python import PythonOperator
except ImportError:
    DAG = None

def extract(**_): print("extract: read raw data")
def transform(**_): print("transform: clean and validate")
def load(**_): print("load: write to warehouse")

if DAG:
    with DAG("daily_etl", start_date=datetime(2026,1,1), schedule="@daily",
             default_args={"retries":2,"retry_delay":timedelta(minutes=5)}, catchup=False) as dag:
        PythonOperator(task_id="extract", python_callable=extract)
        PythonOperator(task_id="transform", python_callable=transform)
        PythonOperator(task_id="load", python_callable=load)
else:
    print("Airflow not installed; DAG structure defined in this file.")
