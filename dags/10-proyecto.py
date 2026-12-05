from datetime import datetime
from pathlib import Path
import csv

from airflow.sdk import DAG, BaseOperator
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.sensors.filesystem import FileSensor


# Carpeta compartida de Docker
DATA_PATH = "/opt/airflow/logs/proyecto"


# Operador personalizado para notificaciones
class NotificationOperator(BaseOperator):

    template_fields = ("message",)

    def __init__(self, message, **kwargs):
        super().__init__(**kwargs)
        self.message = message

    def execute(self, context):
        self.log.info(self.message)


# Función para simular los datos del satélite
def generate_platzi_data(**context):

    students = [
        "Maria Cruz",
        "Daniel Crema",
        "Elon Musk",
        "Karol Castrejon",
        "Freddy Vega"
    ]

    timestamp = context["logical_date"]
    date = context["ds_nodash"]

    folder = Path(DATA_PATH)
    folder.mkdir(parents=True, exist_ok=True)

    file_path = folder / f"platzi_data_{date}.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerow(["student", "timestamp"])

        for student in students:
            writer.writerow([student, timestamp])

    print(f"Archivo generado: {file_path}")


# Definición del DAG
with DAG(
    dag_id="10-proyecto-platzi",
    description="Platzi explora el espacio",

    schedule="@once",
    start_date=datetime(2026, 12, 1),

    catchup=False,
    max_active_runs=1

) as dag:

    # Tarea 1: Simular autorización de la NASA
    t1 = BashOperator(
        task_id="nasa_authorization",
        bash_command=(
            'mkdir -p /opt/airflow/logs/proyecto && '
            'sleep 20 && echo "OK" > '
            '/opt/airflow/logs/proyecto/response_{{ ds_nodash }}.txt'
        )
    )

    # Tarea 2: Esperar autorización
    t2 = FileSensor(
        task_id="wait_authorization",
        fs_conn_id="fs_default",
        filepath=(
            "/opt/airflow/logs/proyecto/"
            "response_{{ ds_nodash }}.txt"
        ),
        poke_interval=5,
        timeout=120,
        mode="reschedule"
    )

    # Tarea 3: Descargar información de SpaceX
    t3 = BashOperator(
        task_id="download_spacex_data",
        bash_command=(
            "curl -fL --max-time 60 "
            "https://api.spacexdata.com/v4/history "
            "-o /opt/airflow/logs/proyecto/"
            "history_{{ ds_nodash }}.json"
        )
    )

    # Tarea 4: Generar datos del satélite
    t4 = PythonOperator(
        task_id="generate_platzi_data",
        python_callable=generate_platzi_data
    )

    # Tarea 5: Visualizar archivos
    t5 = BashOperator(
        task_id="show_data",
        bash_command=(
            "ls -lh /opt/airflow/logs/proyecto && "
            "head /opt/airflow/logs/proyecto/"
            "platzi_data_{{ ds_nodash }}.csv"
        )
    )

    # Tarea 6: Notificar a los equipos
    t6 = NotificationOperator(
        task_id="notify_teams",
        message=(
            "Los datos de Platzi y SpaceX correspondientes "
            "al día {{ ds }} están disponibles para los "
            "equipos de análisis y marketing."
        )
    )

    # Dependencias
    t1 >> t2 >> t3 >> t4 >> [t5, t6]