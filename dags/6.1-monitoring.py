from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime


def myfunction():
    raise Exception("Esta es una excepción para probar el monitoreo de nuestro DAG")
    

with DAG(
    dag_id="6.1-monitoring",
    description="Monitoreando nuestro DAG",

    schedule="@daily",

    start_date=datetime(2026, 12, 1),
    end_date=datetime(2026, 12, 31),

    catchup=True,
    max_active_runs=1

) as dag:

    t1 = BashOperator(
        task_id="tarea1",
        bash_command="sleep 2 && echo 'Primera tarea!'"
    )

    t2 = BashOperator(
        task_id="tarea2",
        bash_command="sleep 2 && echo 'Segunda tarea!'"
    )

    t3 = BashOperator(
        task_id="tarea3",
        bash_command="sleep 2 && echo 'Tercera tarea!'"
    )

    t4 = PythonOperator(
        task_id="tarea4",
        python_callable=myfunction
    )

    t5 = BashOperator(
        task_id="tarea5",
        bash_command="sleep 2 && echo 'Cuarta tarea!'"
    )

    t1 >> t2 >> t3 >> t4 >> t5