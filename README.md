# E-Commerce Data Pipeline
This is an exceptional project. Building a pipeline with this specific stack—merging streaming and batch ingestion, utilizing Medallion architecture, and enforcing CI/CD—is exactly the kind of production-grade work that hiring managers look for in Lead Data Engineers and Snowflake Technical Lead roles.

# Tech Stack : 
- Apache Airflow
- dbt
- Snowflake
- AWS S3
- Docker

# Repository Structure
ecommerce-data-pipeline/
│
├── airflow/                         # Orchestration layer
│   ├── dags/
│   │   ├── ecommerce_pipeline.py
│   │   └── dq_pipeline.py
│   │
│   ├── plugins/                    # Optional (custom operators/hooks)
│   ├── logs/                       # Local logs (gitignored)
│   └── Dockerfile
│
├── dbt/                            # Transformation layer
│   ├── models/
│   │   ├── staging/
│   │   │   └── stg_orders.sql
│   │   │
│   │   ├── marts/
│   │   │   ├── fact_orders.sql
│   │   │   └── dim_customers.sql
│   │
│   ├── tests/
│   │   └── schema.yml
│   │
│   ├── macros/
│   ├── snapshots/
│   ├── seeds/
│   │   └── sample_data.csv
│   │
│   ├── dbt_project.yml
│   └── profiles.yml                # local only (DO NOT push secrets)
│
├── scripts/                        # Data ingestion layer
│   ├── extract_api.py
│   ├── upload_s3.py
│   └── utils.py
│
├── infrastructure/                 # Infra configs (optional but strong signal)
│   ├── snowflake/
│   │   ├── create_db.sql
│   │   ├── create_stage.sql
│   │   └── create_pipe.sql
│   │
│   └── airflow/
│       └── connections.md
│
├── docker/                         # Container configs
│   ├── docker-compose.yml
│   └── .env
│
├── .github/
│   └── workflows/
│       └── ci.yml                  # CI/CD pipeline
│
├── requirements.txt
├── .gitignore
├── README.md
└── LICENSE
