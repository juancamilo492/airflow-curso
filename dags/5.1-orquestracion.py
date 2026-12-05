from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime


with DAG(
    dag_id="5.1-orquestracion",
    description="Probando la orquestración",
    
    # Acá podemos definir la frecuencia con la 
    # que queremos que se ejecute nuestro DAGs
    schedule="@daily", 
    
    # Se puede definir la fecha de 
    # inicio y de fin de nuestro DAG,
    start_date=datetime(2026, 12, 1),
    end_date=datetime(2026, 12, 31),
    
    default_args={
        # Esta tarea depende de la ejecución de la tarea anterior
        "depends_on_past": True,
        "max_active_runs": 1
    },
    
    catchup=True

        
) as dag:

    t1 = BashOperator(
        task_id="tarea_1",
        bash_command="sleep 2 && echo 'Tarea 1 finalizada'"
    )
    
    t2 = BashOperator(
        task_id="tarea_2",
        bash_command="sleep 2 && echo 'Tarea 2 finalizada'"
    )

    t3 = BashOperator(
        task_id="tarea_3",
        bash_command="sleep 2 && echo 'Tarea 3 finalizada'"
    )
    
    t4 = BashOperator(
        task_id="tarea_4",
        bash_command="sleep 2 && echo 'Tarea 4 finalizada'"
    )
    
    # t1 se ejecuta antes que t2, y t2 se ejecuta antes que t3 
    # y t4, las cuales se ejecutan en paralelo
    
    t1 >> t2 >> [t3, t4] 