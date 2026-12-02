from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

# Se define la función que se va a ejecutar dentro del PythonOperator

def print_hola():
    print("Hola desde PythonOperator")

with DAG(
    dag_id="python_operator",
    description="Este es una prueba de DAG con PythonOperator",
    schedule="@once",      
    start_date=datetime(2026, 12, 1),
    catchup=False,
        
) as dag:
    t1 = PythonOperator(
        task_id="hola_python",
        
        # Este atributo sirve para pasar nuestra función de Python
        python_callable=print_hola
    )