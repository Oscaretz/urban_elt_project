from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Configuración de rutas
DAGS_FOLDER = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(DAGS_FOLDER)
sys.path.insert(0, os.path.join(PROJECT_ROOT, 'scripts'))

# Importamos TODAS las funciones
from extract import extract_sensor_data
from transform import transform_data_sql
from dashboard import generate_dashboard  # <--- Agregamos esto

default_args = {
    'owner': 'data_engineer',
    'retries': 2,
    'retry_delay': timedelta(minutes=1)
}

with DAG(
    'urban_air_quality_elt',
    default_args=default_args,
    description='ELT Pipeline para sensores urbanos',
    schedule_interval='@hourly',
    start_date=datetime(2025, 12, 1),
    catchup=False,
    tags=['ELT', 'duckdb', 'parquet']
) as dag:

    # Task 1: Extract & Load (Raw)
    t1_extract_load = PythonOperator(
        task_id='extract_and_load_raw',
        python_callable=extract_sensor_data
    )

    # Task 2: Transform (SQL via DuckDB)
    t2_transform = PythonOperator(
        task_id='transform_in_warehouse',
        python_callable=transform_data_sql
    )

    # Task 3: Dashboard (Reporte Final) <--- Agregamos esta tarea
    t3_dashboard = PythonOperator(
        task_id='generate_dashboard_report',
        python_callable=generate_dashboard
    )

    # Definimos el flujo completo
    t1_extract_load >> t2_transform >> t3_dashboard