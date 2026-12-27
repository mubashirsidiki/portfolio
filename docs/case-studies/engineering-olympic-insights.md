[← Back to Projects](../projects/index.md)

# Engineering Olympic Insights

A cloud data pipeline on Azure that pulls raw Olympic Games datasets from Kaggle, cleans and joins them with Spark on Databricks, and serves structured data for SQL queries and dashboards in Azure Synapse.

---

## What It Does

- Automates raw dataset ingestion from Kaggle into Azure Data Lake Storage.
- Cleans messy historical data across multiple Olympic editions using PySpark in Azure Databricks.
- Infers schemas, handles missing values, and joins athlete, event, and results tables.
- Saves structured output back to Data Lake as CSV and Parquet for querying in Azure Synapse Analytics.
- Sets up clean, joined datasets ready for downstream Spark MLlib or Azure ML experiments (medal forecasting, trend detection, NLP over athlete bios).

---

## How It Works

An Azure Data Factory pipeline runs on schedule or manual trigger to fetch the raw Kaggle datasets and land them in Azure Data Lake Storage, organized by Olympics edition and data type.

From there, Databricks notebooks run PySpark jobs to infer schemas, normalize formats across editions, fill or handle missing values, and establish relationships across athletes, events, and results. The transformed files are written back to Azure Data Lake.

Analysts then query the cleaned tables directly in Azure Synapse Analytics using SQL or view medal counts, athlete performance, and event statistics in Synapse dashboards. Predictive modeling and NLP haven't been built into the current version, but the storage layout is structured for Spark MLlib or Azure ML pipelines to plug straight in.

---

## Architecture

<p style="text-align:center;">
  <img src="../../assets/images/projects/olympics-chart.png" alt="Engineering Olympic Insights architecture diagram" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## Tech Stack

- **Orchestration:** Azure Data Factory
- **Transformation:** Azure Databricks (Apache Spark, PySpark)
- **Storage:** Azure Data Lake Storage (CSV/Parquet)
- **Analytics & Dashboards:** Azure Synapse Analytics (SQL, dashboards)
- **Cloud:** Microsoft Azure
- **Planned ML hooks:** Apache Spark MLlib, Azure ML, GPT-4 for text analytics
