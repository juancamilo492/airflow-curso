from datetime import datetime
from airflow.sdk import DAG, TriggerRule
from airflow.providers.standard.operators.python import BranchPythonOperator
from airflow.providers.standard.operators.empty import EmptyOperator


def elegir_ruta():
    numero = 10

    if numero >= 5:
        return "ruta_a"
    else:
        return "ruta_b"


with DAG(
    dag_id="9-BranchPythonOperator",
    description="Probando el BranchPythonOperator",
    schedule="@once",
    start_date=datetime(2026, 12, 1),
    catchup=False,
    max_active_runs=1

) as dag:

    inicio = EmptyOperator(
        task_id="inicio"
    )

    branch = BranchPythonOperator(
        task_id="elegir_ruta",
        python_callable=elegir_ruta
    )

    ruta_a = EmptyOperator(
        task_id="ruta_a"
    )

    ruta_b = EmptyOperator(
        task_id="ruta_b"
    )

    fin = EmptyOperator(
        task_id="fin",
        trigger_rule=TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS
    )

    inicio >> branch >> [ruta_a, ruta_b] >> fin