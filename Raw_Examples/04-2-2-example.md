# 4.4.2 Search the codebase

Instead of;

```text
 @workspace Trace the request lifecycle
 for POST /api/orders — from the Express
 router through middleware to the database
 query in orders.repository.ts.
 ```

Based on an ETL workflow of;

<center>

```text
Terradata (Source sales transactions) 
|
|
Extract using Python / SQL:
Python ETL (Extract - Transform - Validate)
|
|
Write Parquet files:
Amazon S3 (Raw / Staging / Curated data)
|
|
Catalog and table management:
AWS Glue + Apache Iceberg (Managed analytical tables)
|
|
SQL querying
|
|
Athena + Power BI (Analytical queries and reporting)
```

</center>

 In data we might write;

```text
@workspace Trace the ETL pipeline lifecycle for
the Sales data process — from the source extraction
in Teradata, through Python transformations and
data quality validation, to the final load into
the AWS S3/Iceberg table.

Identify the key modules, functions, dependencies,
configuration and error-handling mechanisms involved.
```