from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime


def print_hola():
    print("Hola desde PythonOperator")

with DAG(
    dag_id="dependencias",
    description="Nuestro primer DAG con dependencias entre tareas",
    schedule="@once",      
    start_date=datetime(2026, 12, 1),
    catchup=False,
        
) as dag:
    t1 = PythonOperator(
        task_id="tarea_1",
        # Este atributo sirve para pasar nuestra función de Python
        python_callable=print_hola
    )
    
    t2 = BashOperator(
        task_id="tarea_2",
        bash_command="echo 'Hola desde BashOperator tarea_2'"
    )
    
    t3 = BashOperator(
        task_id="tarea_3",
        bash_command="echo 'Hola desde BashOperator tarea_3'"
    )
    
    t4 = BashOperator(
        task_id="tarea_4",
        bash_command="echo 'Hola desde BashOperator tarea_4'"
    )
    
    # Sirve para definir la dependencia entre tareas, en este caso, t1 se ejecuta antes que t2
    
    t1.set_downstream(t2) 
    
    t2.set_downstream([t3, t4])  # t2 se ejecuta antes que t3 y t4, las cuales se ejecutan en paralelo
    
    # Método con bitshift
    
    # t1 >> t2 >> [t3, t4]
