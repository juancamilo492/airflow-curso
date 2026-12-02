from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

def saludar():
    print("Hola desde Airflow")

with DAG("saludo_v2", schedule_interval="@daily", start_date=days_ago(1)) as dag:
    tarea = PythonOperator(task_id="saludar", python_callable=saludar)