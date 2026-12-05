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
    dag_id="6.2-monitoring-trigger",
    description="Monitoreando nuestro DAG",

    schedule="@daily",

    start_date=datetime(2026, 12, 1),
    end_date=datetime(2026, 12, 31),

    catchup=True,
    max_active_runs=1

) as dag:

    t1 = BashOperator(
        task_id="tarea1",
        bash_command="sleep 2 && echo 'Primera tarea!'",
        trigger_rule=TriggerRule.ALL_SUCCESS
    )

    t2 = BashOperator(
        task_id="tarea2",
        bash_command="sleep 2 && echo 'Segunda tarea!'",
        retries=2,
        retry_delay=5,
        trigger_rule=TriggerRule.ALL_SUCCESS,
        depends_on_past=True
    )

    t3 = BashOperator(
        task_id="tarea3", 
        bash_command="sleep 2 && echo 'Tercera tarea!'",
        trigger_rule=TriggerRule.ALWAYS
    )

    t4 = PythonOperator(
        task_id="tarea4",
        python_callable=myfunction,
        retries=2,
        retry_delay=5,
        trigger_rule=TriggerRule.ALL_SUCCESS,
        depends_on_past=True
    )

    t5 = BashOperator(
        task_id="tarea5",
        bash_command="sleep 2 && echo 'Cuarta tarea!'"
    )

    t1 >> t2 >> t3 >> t4 >> t5