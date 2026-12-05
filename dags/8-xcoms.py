from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator


default_args = {
    "depends_on_past": True
}


def myfunction(**context):
    print(context["ti"].xcom_pull(task_ids="tarea2"))


with DAG(
    dag_id="8-XCom",
    description="Probando los XCom",
    schedule="@once",
    start_date=datetime(2026, 12, 1),
    default_args=default_args,
    max_active_runs=1,
    catchup=True

) as dag:

    t1 = BashOperator(
        task_id="tarea1",
        bash_command="sleep 5 && echo $((3 * 8))"
    )

    t2 = BashOperator(
        task_id="tarea2",
        bash_command="sleep 3 && echo {{ ti.xcom_pull(task_ids='tarea1') }}"
    )

    t3 = PythonOperator(
        task_id="tarea3",
        python_callable=myfunction
    )

    t1 >> t2 >> t3