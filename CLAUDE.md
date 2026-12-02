# Airflow - Curso de Fundamentos (Platzi)

Repo de práctica del curso. El curso usa Airflow 2.3.3, pero este entorno corre **Airflow 3.3.2**.
Al adaptar código del curso, tradúcelo siempre a la sintaxis de Airflow 3.

## Entorno
- Windows. Comandos en PowerShell.
- Airflow corre en Docker Compose (CeleryExecutor), desde `C:\dev\airflow`.
- UI: http://localhost:8080 (usuario y contraseña: airflow / airflow, solo local).
- Prender: `docker compose start` · Apagar: `docker compose stop`
- Logs: `docker compose logs -f airflow-scheduler` (o `airflow-dag-processor` si un DAG no aparece).
- Usar `stop`/`start`, no `down`, salvo que se cambie `docker-compose.yaml` o `.env`.

## Convenciones de Airflow 3
- Imports: `from airflow.sdk import dag, task` (TaskFlow API preferida).
- `schedule=` (no `schedule_interval`), fechas fijas con `datetime(...)` (no `days_ago`).
- `logical_date` en vez de `execution_date`. `catchup=False` por defecto.
- Operadores clásicos desde providers, p. ej. `airflow.providers.standard.operators.python`.
- Configuración de Airflow: con variables `AIRFLOW__SECCION__OPCION` en `docker-compose.yaml`, no editando `config/airflow.cfg`.

## Estructura
- `dags/`: un archivo por DAG, nombre en snake_case igual al `dag_id`.
- Sin código pesado (consultas, llamadas a APIs) fuera de las tareas.
- Por XCom solo datos pequeños; los datos grandes van a archivo o tabla.

## Reglas
- No leer, mostrar ni modificar `.env`.
- No ejecutar `docker compose down --volumes` sin pedir confirmación (borra la base de datos).
- Commits en formato Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`).
- Estoy aprendiendo: no escribas ni corrijas DAGs por mí a menos que te lo pida explícitamente. Primero dame pistas y explícame el concepto.