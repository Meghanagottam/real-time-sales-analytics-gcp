# Real-Time Sales Analytics Data Platform | Google Cloud Inspired

This project demonstrates the design and implementation of a real-time and batch data engineering platform inspired by Google Cloud Platform (GCP).

It simulates core GCP services such as Pub/Sub, Dataflow, Dataproc (Spark), BigQuery, and Cloud Composer to demonstrate modern data platform architecture.

---

## 📌 Project Objective

To design and implement an end-to-end data engineering solution that supports:

- Real-time streaming data ingestion
- Batch data processing
- Data lake architecture
- Data warehouse modeling
- Workflow orchestration
- Analytics-ready data transformation

---

## 🛠️ Tech Stack & Concepts

- Google Cloud Platform (Architecture Inspired)
- Pub/Sub (Event Ingestion - Simulated)
- Dataflow (Streaming Processing - Simulated)
- Dataproc with Apache Spark (Batch Processing - Simulated)
- BigQuery (Data Warehouse Design Concept)
- Google Cloud Storage (Data Lake Design Concept)
- Cloud Composer (Airflow - Orchestration Concept)
- dbt (Data Transformation Concept)
- Python
- Pandas
- VS Code
- Git & GitHub

---

## 📐 Architecture Overview

1. Sales events are generated using a Pub/Sub-style publisher.
2. Streaming pipeline processes events in real time.
3. Batch pipeline aggregates sales data using Spark-style transformations.
4. Processed data is prepared for analytics and reporting.

---

## ⚙️ How to Run Locally

### Step 1: Install Dependencies

```bash
python -m pip install -r requirements.txt
### Step 2: Run Pub/Sub Simulation
python pubsub/publisher.py
Expected Output:
Sales events are published in JSON format.
###Step 3: Run Streaming Pipeline (Dataflow Simulation)
python dataflow/streaming_pipeline.py
Expected Output:
Real-time processing of sales events.
###Step 4: Run Batch Processing (Dataproc / Spark Simulation)
python dataproc/batch_transform_spark.py
Expected Output:
Aggregated product-level sales data.
📸 Execution Screenshots
Pubsub Simulation Output
Streaming Pipeline Output
Batch Processing Output
###project structure
real-time-sales-analytics-gcp/
│
├── pubsub/
│   └── publisher.py
│
├── dataflow/
│   └── streaming_pipeline.py
│
├── dataproc/
│   └── batch_transform_spark.py
│
├── airflow/
│   └── sales_pipeline_dag.py
│
├── dbt/
│   └── sales_model.sql
│
├── data/
│   └── sample_sales_data.json
│
├── screenshots/
│   ├── pubsub_output.png
│   ├── streaming_output.png
│   └── batch_output.png
│
├── requirements.txt
└── README.md
