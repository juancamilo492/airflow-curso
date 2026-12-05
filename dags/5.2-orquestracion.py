from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
from datetime import datetime

with DAG(
    dag_id="5.2-orquestracion",
    description="Probando la orquestración",

    schedule="0 7 * * 1",

    start_date=datetime(2026, 11, 1),
    end_date=datetime(2026, 12, 31),

    default_args={
        "depends_on_past": True
    },

    max_active_runs=1,
    catchup=True

) as dag:

    t1 = EmptyOperator(task_id="tarea_1")
    t2 = EmptyOperator(task_id="tarea_2")
    t3 = EmptyOperator(task_id="tarea_3")
    t4 = EmptyOperator(task_id="tarea_4")

    t1 >> t2 >> t3 >> t4