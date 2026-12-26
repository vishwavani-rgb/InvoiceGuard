from datetime import datetime
from pathlib import Path
import subprocess
import sys

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

PROJECT_DIR = Path("/opt/airflow/invoiceguard")


def run_etl_pipeline():
    script = PROJECT_DIR / "run_pipeline.py"

    subprocess.run(
        [sys.executable, str(script)],
        cwd=str(PROJECT_DIR),
        check=True
    )


def load_snowflake():
    script = PROJECT_DIR / "load_to_snowflake.py"

    subprocess.run(
        [sys.executable, str(script)],
        cwd=str(PROJECT_DIR),
        check=True
    )


with DAG(
    dag_id="invoiceguard_pipeline",
    start_date=datetime(2026, 12, 24),
    schedule=None,
    catchup=False,
    tags=["InvoiceGuard", "Data Engineering"],
) as dag:

    etl = PythonOperator(
        task_id="run_postgresql_etl",
        python_callable=run_etl_pipeline,
    )

    snowflake = PythonOperator(
        task_id="load_snowflake",
        python_callable=load_snowflake,
    )

    etl >> snowflake