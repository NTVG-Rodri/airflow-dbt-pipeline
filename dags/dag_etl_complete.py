import sys
sys.path.insert(0, 'opt/airflow/dags')
sys.path.insert(0, '/opt/airflow/scripts')

from extract_sales import extract_and_load
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime



with DAG(
    dag_id='dag_etl_complete',
    start_date=datetime(2024, 1, 1),
    schedule='@daily',
    catchup=False,
) as dag:

    extract = PythonOperator(
        task_id='extract_and_load',
        python_callable=extract_and_load,
    )

    transform = BashOperator(
        task_id='transform_with_dbt',
        bash_command='/home/airflow/.local/bin/dbt build --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt'
    )

    extract >> transform
