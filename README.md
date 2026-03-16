Airflow + dbt + PostgreSQL Pipeline
A local data engineering pipeline built with Apache Airflow, dbt and PostgreSQL.
Fully containerized with Docker.

The piplene extracts sales data using Python script, loads it into a PostgreSQL data base, and transform it with dbt models organized in staging and mart layers.

Tech Stack
_ Apache Airflow 2.8: Pipeline orchestration.
_ dbt 1.9 (dbt-postgres): Data transformation..
_ PostgreSQL 13: Data base.
_ Docker and Docker compose: Containerization.
_ pgAdmin 4: Database UI.
_ WSL2 + VSCode: Local development enviroment.

Project Structure

DOCKER-AIRFLOW/
├── dags/
│   └── dag_etl_complete.py       
├── dbt/
│   ├── models/
│   │   ├── staging/
│   │   │   ├── stg_sales.sql     
│   │   │   └── sources.yml       
│   │   └── marts/
│   │       ├── ranking_products.sql   
│   │       └── sales_per_month.sql   
│   ├── profiles.yml.example      
│   └── dbt_project.yml
├── scripts/
│   └── extract_sales.py          
├── Dockerfile                    
├── docker-compose.yaml
├── .env.example
└── .gitignore


Pipeline DAG
1. extract_and_load: Python operator that inserts 10 random sales records into the ventas table in PostgreSQL.
2. dbt_build: bash operator that runs dbt build, executing all models and tests in order.

dbt Models
_ stg_sales (Staging): Cleans and casts raw sales columns.
_ ranking_products (Marts): Products ranked by total revenue.
_ sales_per_month (Marts): Monthly sales aggregated by product.

