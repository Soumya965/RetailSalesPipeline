# Retail Sales Data Engineering Pipeline — Architecture

## 1. Overview

This project implements an end-to-end retail sales data engineering pipeline using a **Medallion Architecture**.

The pipeline ingests transactional data from a MySQL OLTP database, processes it using PySpark, and produces business-ready datasets and KPIs through Bronze, Silver, and Gold layers.

All data used in this project is synthetic data generated specifically for demonstration and learning purposes.

---

## 2. Current Local Architecture

```text
                    ┌──────────────────────┐
                    │      MySQL OLTP      │
                    │    retail_oltp DB    │
                    └──────────┬───────────┘
                               │
                         JDBC / PySpark
                               │
                               ▼
              ┌────────────────────────────────┐
              │          BRONZE LAYER           │
              │                                │
              │  Raw ingestion                 │
              │  Ingestion metadata            │
              │  Basic data validation         │
              │                                │
              │ customers                      │
              │ products                       │
              │ stores                         │
              │ sales_transactions              │
              └───────────────┬────────────────┘
                              │
                              ▼
              ┌────────────────────────────────┐
              │          SILVER LAYER           │
              │                                │
              │ Standardization                │
              │ Deduplication                  │
              │ Data cleaning                  │
              │ Enrichment / joins              │
              │                                │
              │ customers                      │
              │ products                       │
              │ stores                         │
              │ sales                          │
              └───────────────┬────────────────┘
                              │
                              ▼
              ┌────────────────────────────────┐
              │           GOLD LAYER            │
              │                                │
              │ Business-ready KPI datasets    │
              │                                │
              │ Sales Summary                  │
              │ Product Performance            │
              │ Customer Retention             │
              └───────────────┬────────────────┘
                              │
                              ▼
                  ┌────────────────────────┐
                  │    Analytics / BI      │
                  │  SQL / Power BI        │
                  └────────────────────────┘
```

---

## 3. Bronze Layer

The Bronze layer is responsible for ingesting data from the MySQL OLTP database into the data lake structure.

### Responsibilities

* Read source tables through JDBC.
* Preserve the source structure.
* Add ingestion metadata.
* Perform basic validation.
* Store invalid records separately where applicable.
* Persist the ingested data in Parquet format.

### Source tables

* `customers`
* `products`
* `stores`
* `sales_transactions`

---

## 4. Silver Layer

The Silver layer converts the ingested Bronze data into clean and standardized datasets suitable for downstream analytics.

### Responsibilities

* Standardize columns and data types.
* Remove duplicate records.
* Handle data-quality issues.
* Perform required joins and enrichment.
* Create analytics-friendly normalized datasets.
* Prepare clean transactional data for Gold-layer processing.

---

## 5. Gold Layer

The Gold layer contains business-oriented datasets and KPIs designed for analytical consumption.

### Current KPIs

#### Sales Summary

Provides aggregated sales metrics such as:

* Total sales
* Transaction counts
* Quantity sold
* Average transaction value
* Store-level sales metrics

#### Product Performance

Provides:

* Product-level sales
* Category-level sales
* Brand-level performance
* Product revenue
* Quantity sold
* Average transaction value

#### Customer Retention

Provides:

* New vs repeat customers
* Customer purchase behavior
* Store-level monthly retention
* Repeat-customer metrics

#### Employee Incentives (Not yet implemented)

Provides employee-level incentive calculations based on sales performance.

---

## 6. Data Format

Parquet is used for the Bronze, Silver, and Gold datasets.

Parquet provides:

* Columnar storage
* Compression
* Efficient analytical reads
* Schema preservation
* Better performance for Spark-based processing

---

## 7. Project Execution

The pipeline is structured so that individual layer jobs can be executed independently during development.

The planned `main.py` entry point will provide a centralized way to execute the complete pipeline:

```text
main.py
   │
   ├── Bronze
   │     ├── Customers
   │     ├── Products
   │     ├── Stores
   │     └── Sales
   │
   ├── Silver
   │     ├── Customers
   │     ├── Products
   │     ├── Stores
   │     └── Sales
   │
   └── Gold
         ├── Sales Summary
         ├── Product Performance
         ├── Customer Retention
         └── Employee Incentives
```

---

## 8. Production Architecture

The current implementation runs locally using MySQL and PySpark.

The architecture is designed to be extended to AWS for a production-style deployment.

```text
                    ┌──────────────────────┐
                    │      MySQL OLTP      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     AWS S3           │
                    │   Bronze Layer       │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     EMR / Spark       │
                    │   Silver Processing  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │       S3 Gold        │
                    │   Business KPIs      │
                    └──────────┬───────────┘
                               │
                    ┌──────────┴───────────┐
                    ▼                      ▼
             ┌──────────────┐       ┌──────────────┐
             │   Redshift   │       │    Athena    │
             └──────┬───────┘       └──────┬───────┘
                    │                      │
                    └──────────┬───────────┘
                               ▼
                        ┌─────────────┐
                        │   Power BI  │
                        └─────────────┘
```

### Planned AWS Components

| Component             | Purpose                              |
| --------------------- | ------------------------------------ |
| Amazon S3             | Data lake storage                    |
| Amazon EMR            | Distributed Spark processing         |
| AWS Glue              | Data catalog and metadata management |
| Amazon Athena         | SQL-based querying                   |
| Amazon Redshift       | Data warehouse / analytical serving  |
| Apache Airflow / MWAA | Pipeline orchestration               |
| AWS Lambda            | Event-driven processing              |
| Amazon CloudWatch     | Monitoring and logging               |
| Amazon SNS            | Pipeline notifications               |

---

## 9. Design Principles

The project follows these key data engineering principles:

* Separation of ingestion, transformation, and analytical layers.
* Idempotent batch processing where applicable.
* Data-quality validation before downstream processing.
* Deduplication and standardization in the Silver layer.
* Business-specific transformations in the Gold layer.
* Parquet-based analytical storage.
* Configuration and credentials separated from application code.
* Modular Spark jobs that can be orchestrated independently.
* Clear separation between development/local architecture and production deployment architecture.
