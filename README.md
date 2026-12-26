\# InvoiceGuard â€“ End-to-End Invoice Data Engineering Pipeline



InvoiceGuard is a data engineering project designed to automate invoice ingestion, cleaning, validation, processing, and analytics using modern data engineering technologies.



The project combines batch ETL processing, Kafka-based streaming, PostgreSQL storage, Snowflake cloud warehousing, and Apache Airflow orchestration.



\## Architecture



```mermaid

flowchart TD

&#x20;   A\[Invoice CSV Files] --> B\[Python ETL Pipeline]

&#x20;   B --> C\[Data Cleaning]

&#x20;   C --> D\[Data Transformation]

&#x20;   D --> E\[Data Validation]

&#x20;   E --> F\[PostgreSQL]

&#x20;   F --> G\[Snowflake]

&#x20;   H\[Kafka Producer] --> I\[Kafka Topic]

&#x20;   I --> J\[Kafka Consumer]

&#x20;   J --> F

&#x20;   K\[Apache Airflow] --> B

&#x20;   K --> G

```



\## Technology Stack



| Category | Technologies |

|---|---|

| Programming | Python |

| Data Processing | Pandas, NumPy |

| Database | PostgreSQL |

| Streaming | Apache Kafka |

| Cloud Warehouse | Snowflake |

| Workflow Orchestration | Apache Airflow |

| Containerization | Docker, Docker Compose |

| Data Validation | Python validation modules |

| Version Control | Git, GitHub |



\## Key Features



\- Automated invoice data extraction from CSV files.

\- Data cleaning and duplicate removal.

\- Invoice transformation and validation.

\- PostgreSQL database integration.

\- Kafka producer and consumer for invoice streaming.

\- Duplicate-safe invoice insertion.

\- PostgreSQL-to-Snowflake data loading using MERGE.

\- Airflow DAG orchestration.

\- Docker-based Airflow environment.

\- Separate staging, intermediate and mart layers.



\## Project Structure



```text

InvoiceGuard/

â”‚

â”œâ”€â”€ dags/

â”‚   â””â”€â”€ invoiceguard\_pipeline.py

â”‚

â”œâ”€â”€ ingestion/

â”‚   â”œâ”€â”€ extract/

â”‚   â”œâ”€â”€ producers/

â”‚   â”œâ”€â”€ consumers/

â”‚   â””â”€â”€ load\_invoices.py

â”‚

â”œâ”€â”€ processing/

â”‚   â”œâ”€â”€ cleaning/

â”‚   â”œâ”€â”€ transformations/

â”‚   â””â”€â”€ validation/

â”‚

â”œâ”€â”€ warehouse/

â”‚   â”œâ”€â”€ staging/

â”‚   â”œâ”€â”€ intermediate/

â”‚   â””â”€â”€ marts/

â”‚

â”œâ”€â”€ database/

â”œâ”€â”€ data/

â”‚   â””â”€â”€ raw/

â”œâ”€â”€ dashboard/

â”œâ”€â”€ dbt\_project/

â”œâ”€â”€ models/

â”œâ”€â”€ tests/

â”œâ”€â”€ docs/

â”‚

â”œâ”€â”€ run\_pipeline.py

â”œâ”€â”€ load\_to\_snowflake.py

â”œâ”€â”€ test\_snowflake.py

â”œâ”€â”€ verify\_kafka.py

â”œâ”€â”€ docker-compose-airflow.yaml

â”œâ”€â”€ Dockerfile.airflow

â”œâ”€â”€ requirements.txt

â”œâ”€â”€ .env.example

â””â”€â”€ README.md

```



\## Pipeline Workflow



\### 1. Batch ETL



The Python ETL pipeline performs:



1\. Extract invoice records from CSV files.

2\. Clean invalid and duplicate records.

3\. Transform invoice dates and amounts.

4\. Validate required fields and business rules.

5\. Load records into PostgreSQL staging and invoice tables.



Run:



```powershell

python run\_pipeline.py

```



\### 2. Kafka Streaming



Kafka producer publishes invoice messages to a Kafka topic. The consumer reads the messages and inserts valid invoice records into PostgreSQL while handling duplicates.



Run the producer:



```powershell

python -m ingestion.producers.invoice\_producer

```



Run the consumer:



```powershell

python -m ingestion.consumers.invoice\_consumer

```



\### 3. Snowflake Data Warehouse



The project loads PostgreSQL invoice records into the Snowflake `RAW\_INVOICES` table using a MERGE operation.



Run:



```powershell

python load\_to\_snowflake.py

```



\### 4. Airflow Orchestration



Apache Airflow orchestrates the actual ETL and Snowflake loading workflow.



DAG: `invoiceguard\_pipeline`



Tasks:



\- `run\_postgresql\_etl`

\- `load\_snowflake`



The Snowflake task runs only after the PostgreSQL ETL task succeeds.



\## Setup Instructions



\### Prerequisites



\- Python

\- PostgreSQL

\- Docker Desktop

\- Apache Kafka

\- Snowflake account

\- Git



\### 1. Clone the repository



```bash

git clone <YOUR\_GITHUB\_REPOSITORY\_URL>

cd InvoiceGuard

```



\### 2. Create a virtual environment



```powershell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```powershell

pip install -r requirements.txt

```



\### 4. Configure environment variables



Create a `.env` file using `.env.example` as a template.



Configure your own PostgreSQL, Kafka and Snowflake connection details. Never commit `.env` or credentials to GitHub.



\### 5. Run the ETL pipeline



```powershell

python run\_pipeline.py

```



\### 6. Start the Airflow environment



```powershell

docker compose -f docker-compose-airflow.yaml up -d

```



Open:



`http://localhost:8080`



Enable and trigger the `invoiceguard\_pipeline` DAG.



\## Testing and Verification



The following components have been tested during development:



\- PostgreSQL database connectivity.

\- Python ETL execution and validation.

\- Duplicate invoice handling.

\- Kafka producer and consumer communication.

\- Kafka-to-PostgreSQL invoice insertion.

\- Snowflake connectivity and table creation.

\- PostgreSQL-to-Snowflake loading.

\- Airflow DAG execution.

\- Successful execution of both Airflow pipeline tasks.



\## Project Objective



The objective of InvoiceGuard is to demonstrate practical data engineering concepts through an integrated invoice processing workflow, including batch processing, streaming ingestion, relational databases, cloud data warehousing, data quality checks, and workflow orchestration.



\## Author



\*\*L Vishwavani\*\*



Data Engineering | Python | SQL | PostgreSQL | Kafka | Snowflake | Apache Airflow
