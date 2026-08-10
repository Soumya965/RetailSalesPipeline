# Retail Sales Data Engineering Pipeline

## 1. Project Overview

RetailMart is a retail company operating multiple stores and generating daily point-of-sale (POS) transaction data.

This project implements an end-to-end data engineering pipeline to ingest, validate, transform, enrich, and aggregate retail sales data for business analytics.

The pipeline follows a **Medallion Architecture** with Bronze, Silver, and Gold layers and is designed to support business use cases such as employee incentives, customer retention, loyalty analysis, and product discount analysis.

The project is being developed locally using MySQL, Python, and PySpark, with an architecture designed to evolve toward AWS-based production infrastructure.

---

## 2. Business Problem

RetailMart generates transactional data across multiple stores, including:

* Customer information
* Product information
* Store information
* Employee information
* Sales transactions

Raw transactional data may contain:

* Duplicate records
* Missing values
* Invalid transaction amounts
* Inconsistent data formats
* Invalid references between transactional and master data

The objective of this project is to build a reliable data pipeline that converts raw transactional data into trusted datasets that can be used for business reporting and analytics.

### Business Questions

The pipeline is designed to support questions such as:

* How much incentive should each employee receive each month?
* Which customers are actively participating in the loyalty program?
* What is the customer retention rate?
* Which products receive the highest discounts?
* Which stores generate the highest sales?
* How do sales trends change over time?

---

## 3. Architecture

The project follows a **Medallion Architecture**:

```text
                    Retail POS Data
                          │
                          ▼
                    ┌───────────┐
                    │   MySQL   │
                    │   OLTP    │
                    └─────┬─────┘
                          │
                          ▼
                  ┌─────────────────┐
                  │     Bronze      │
                  │ Raw Ingestion   │
                  │ + Data Quality  │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │     Silver      │
                  │ Clean + Dedup   │
                  │ Standardize     │
                  │ Enrichment      │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │      Gold       │
                  │ Business KPIs   │
                  │ Aggregations    │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ Analytics / BI  │
                  └─────────────────┘
```

---

## 4. Technology Stack

### Programming & Processing

* Python
* PySpark
* Spark SQL
* SQL

### Database

* MySQL

### Data Engineering

* ETL / ELT
* Medallion Architecture
* Data Quality Checks
* Data Deduplication
* Data Transformation
* Data Partitioning

### Development & Version Control

* Git
* GitHub
* VS Code

### Production Architecture

The pipeline is designed to evolve toward:

* Amazon S3
* Amazon EMR
* AWS Glue
* Amazon Redshift
* Amazon Athena
* Apache Airflow / AWS MWAA
* Amazon CloudWatch
* Amazon SNS

---

## 5. Data Flow

The current local pipeline follows this flow:

```text
MySQL OLTP
    │
    │ Extract
    ▼
Bronze Layer
    │
    │ Validate
    │ Clean
    ▼
Silver Layer
    │
    │ Join Master Data
    │ Deduplicate
    │ Standardize
    ▼
Gold Layer
    │
    │ Aggregate KPIs
    ▼
Analytics / Reporting
```

The pipeline separates raw ingestion from business transformations so that each stage can be independently validated and maintained.

---

## 6. Medallion Layers

### Bronze Layer

The Bronze layer represents the initial ingestion stage.

Responsibilities include:

* Extracting data from the MySQL OLTP database
* Preserving the source data structure
* Performing initial validation
* Identifying invalid records
* Maintaining ingestion-level data quality checks

Example checks include:

```text
Transaction ID must not be NULL
Transaction amount must not be negative
Required columns must be present
Source records must follow the expected schema
```

The Bronze layer is designed to preserve the source data before extensive business transformations are applied.

---

### Silver Layer

The Silver layer contains cleaned and standardized data.

Responsibilities include:

* Removing duplicate records
* Standardizing data types
* Handling invalid or missing values
* Joining transactional data with master data
* Applying business transformation rules
* Creating trusted datasets for downstream processing

Example enrichment:

```text
Sales Transactions
        │
        ├── Product Master
        ├── Customer Master
        ├── Store Master
        └── Employee Master
                │
                ▼
        Enriched Sales Dataset
```

---

### Gold Layer

The Gold layer contains business-ready datasets and aggregated KPIs.

Examples include:

* Monthly employee incentives
* Customer retention metrics
* Loyalty program metrics
* Product discount analysis
* Store-level sales performance
* Monthly sales summaries

The Gold layer is optimized for analytical consumption rather than raw data processing.

---

## 7. Business KPIs

The pipeline supports the following business KPIs.


### Customer Retention

Measure customer activity across different periods to identify retained and inactive customers.

### Loyalty Program

Analyze customer participation and purchasing behavior within the loyalty program.

### Store Performance

Compare sales performance across stores and identify high-performing locations.

---



## 8. Local Setup

### Prerequisites

Install the following:

* Python 3.x
* MySQL Community Server
* MySQL Workbench
* Apache Spark / PySpark
* Git
* VS Code

### Clone the Repository

```bash
git clone https://github.com/Soumya965/RetailSalesPipeline.git

cd RetailSalesPipeline
```

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

Create the required database and tables using the SQL scripts located in:

```text
sql/
```

Database configuration should be provided through environment variables rather than hard-coded credentials.

---

## 9. Running the Pipeline

The pipeline can be executed locally in stages.

### Step 1 — Initialize Database

Run the SQL scripts to create the OLTP database and required tables.

### Step 2 — Generate / Load Source Data

Populate the MySQL database with customer, product, store, employee, and sales transaction data.

### Step 3 — Run Bronze Ingestion

Extract source data from MySQL and perform initial validation and ingestion.

### Step 4 — Run Silver Transformations

Apply:

* Data cleaning
* Standardization
* Deduplication
* Master-data enrichment
* Business transformations

### Step 5 — Run Gold Aggregations

Generate business-level datasets and KPI tables.

---

## 11. Production / AWS Evolution

The local implementation is designed to represent a simplified version of a production data engineering architecture.

A potential AWS implementation would evolve as follows:

```text
                  Source Systems
                       │
                       ▼
                 AWS S3 / Events
                       │
                       ▼
                    Bronze
                       │
                       ▼
               AWS EMR / PySpark
                       │
                       ▼
                    Silver
                       │
                       ▼
               AWS EMR / PySpark
                       │
                       ▼
                     Gold
                       │
                       ▼
                 Amazon Redshift
                       │
                       ▼
                BI / Analytics
```

Additional AWS services can be introduced for orchestration, cataloging, monitoring, and notifications.

### Orchestration

Apache Airflow / AWS MWAA can be used to orchestrate:

* Ingestion jobs
* Transformation jobs
* Dependency management
* Retry handling
* Scheduling

### Data Catalog

AWS Glue Data Catalog can maintain metadata for datasets stored in S3.

### Querying

Amazon Athena and Redshift Spectrum can provide SQL-based access to data stored in S3.

### Monitoring

Amazon CloudWatch can monitor pipeline execution, failures, and infrastructure metrics.

### Notifications

Amazon SNS can be used for pipeline failure and data-arrival notifications.

---

## 12. Future Enhancements

Planned improvements include:

* Implement complete automated orchestration
* Add comprehensive data quality framework
* Add automated unit and integration tests
* Implement incremental data processing
* Implement Slowly Changing Dimensions (SCD)
* Add data lineage
* Add pipeline monitoring and alerting
* Add CI/CD using GitHub Actions
* Add automated documentation
* Deploy the pipeline to AWS
* Add BI dashboards for business KPIs

---

## Project Status

🚧 **Work in Progress**

The project is being developed incrementally, starting with a local MySQL + PySpark implementation and evolving toward a production-oriented cloud data engineering architecture.
