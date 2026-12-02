from airflow import DAG
from datetime import datetime

#Importamos nuestro custom operator desde otro archivo
from hello_operator import HelloOperator

with DAG(
    dag_id="custom_operator",
    description="Este es mi primer custom operator",
    schedule="@once",      
    start_date=datetime(2026, 12, 1),
    catchup=False,
        
) as dag:
    t1 = HelloOperator(
        task_id="tarea_1",
        name="Freddy"
    )