from datetime import datetime, timedelta
from airflow import DAG, task
from airflow.operators.bash import BashOperator
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator

default_args = {
    'owner': 'data_engineering_team',
    'depends_on_past': False,
    'start_date': datetime.today() - timedelta(days=1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'ecommerce_batch_and_dbt_pipeline',
    default_args=default_args,
    description='Orchestrates Batch Python -> Snowflake COPY -> dbt models',
    schedule_interval='@daily',
    catchup=False,
) as dag:

    # Task 1: Generate Fake CSV data and push to S3
    generate_batch_data = BashOperator(
        task_id='generate_batch_data',
        bash_command='python /opt/airflow/python_scripts/batch_generator.py',
    )

    # Task 2: Ingest the new S3 CSVs into Snowflake using a Snowflake Connection
    load_batch_to_snowflake = SnowflakeOperator(
        task_id='load_batch_to_snowflake',
        snowflake_conn_id='snowflake_default',
        sql="""
            USE ROLE SYSADMIN;
            COPY INTO ecom_db.raw.raw_users FROM @ecom_db.raw.batch_stage/users.csv;
            COPY INTO ecom_db.raw.raw_products FROM @ecom_db.raw.batch_stage/products.csv;
        """
    )

    # Task 3: Run dbt Snapshot to capture any Type 2 dimension changes (e.g., price changes)
    run_dbt_snapshot = BashOperator(
        task_id='run_dbt_snapshot',
        bash_command='cd /opt/airflow/dbt_transform && dbt snapshot',
    )

    # Task 4: Run the dbt models to update Silver and Gold layers
    run_dbt_models = BashOperator(
        task_id='run_dbt_models',
        bash_command='cd /opt/airflow/dbt_transform && dbt run',
    )

    # The Architecture Flow (Dependencies)
    generate_batch_data >> load_batch_to_snowflake >> run_dbt_snapshot >> run_dbt_models