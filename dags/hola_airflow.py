from airflow.sdk import dag, task
from datetime import datetime

@dag(
    schedule=None,                     # solo corre cuando lo disparas a mano
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["prueba"],
)
def hola_airflow():

    @task
    def extraer():
        return [10, 20, 30]

    @task
    def transformar(numeros):
        return sum(numeros)

    @task
    def cargar(total):
        print(f"El total es: {total}")

    cargar(transformar(extraer()))

hola_airflow()