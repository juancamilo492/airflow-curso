from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="bash_operator",
    description="Este es una prueba de DAG con BashOperator",
    schedule="@once",      
    start_date=datetime(2026, 12, 1),
    catchup=False,
        
) as dag:
    t1 = BashOperator(
        task_id="hola_bash",
        bash_command="echo 'Hola desde BashOperator'"
    )