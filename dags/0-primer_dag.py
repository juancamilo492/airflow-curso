# Se importa tanto Airflow como la clase DAG y la clase datetime 
# para poder definir la fecha de inicio del DAG.

from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
from datetime import datetime

# En primer lugar, dentro del with, se configura toda la información del DAG

with DAG(
    dag_id="primer_dag",
    description="Este es mi primer DAG",
    schedule="@once",      
    start_date=datetime(2026, 12, 3),
    catchup=False,
    
    # Luego, se definen las tareas que se van a ejecutar dentro del DAG.
    
) as dag:
    t1 = EmptyOperator(task_id="tarea_1")  # Las tareas tienen un task_id único que las identifica