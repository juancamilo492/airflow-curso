from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime
from airflow.sdk import TriggerRule


def myfunction():
    raise Exception(
        "Esta es una excepción para probar el monitoreo de nuestro DAG"
    )    

with DAG(
    dag_id="7.1-sample-dag",
    description="DAG de ejemplo",

    schedule="@daily",

    start_date=datetime(2026, 12, 1),
    end_date=datetime(2026, 12, 31),

    catchup=True,
    max_active_runs=1

) as dag:

    t1 = BashOperator(
        task_id="tarea1",
        bash_command="sleep 2 && echo 'Primera tarea!'",
        depends_on_past=True
    )
    
    t2 = BashOperator(
        task_id="tarea2",
        bash_command="sleep 2 && echo 'Segunda tarea!'",
        depends_on_past=True
    )
    
    t1 >> t2