# Use the official Apache Airflow image
FROM apache/airflow:2.8.1

# Install dbt, Snowflake provider, and Python packages
RUN pip install --no-cache-dir \
    "apache-airflow-providers-snowflake" \
    "dbt-snowflake" \
    "boto3" \
    "faker" \
    "pandas"