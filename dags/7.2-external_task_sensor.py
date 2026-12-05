from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

from datetime import datetime
from airflow.providers.standard.sensors.external_task import ExternalTaskSensor
with DAG(
    dag_id="7.2-external-task-sensor",
    description="Sensor para tareas externas",

    schedule="@daily",

    start_date=datetime(2026, 12, 1),
    end_date=datetime(2026, 12, 31),

    catchup=True,
    max_active_runs=1

) as dag:
    
    t1 = ExternalTaskSensor(
        task_id="sensor_tarea1",
        external_dag_id="7.1-sample-dag",
        external_task_id="tarea1",
        poke_interval=10
    )