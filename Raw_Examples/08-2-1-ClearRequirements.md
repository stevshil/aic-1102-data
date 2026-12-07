# 8.2.1. Clear Requirements

Here is an equivalent requirement for your Commercial Data & Analytics project, using a Python ETL pipeline, Teradata and AWS.

### Example: Create a Sales ETL pipeline

```md
Create a Python ETL pipeline in `src/etl/sales_etl.py` that extracts sales transactions from the Teradata table `EDW.SALES_TRANSACTIONS`.

The pipeline should:

- Extract records updated since the last successful execution using `source_updated_at`.
- Retrieve `transaction_id`, `product_id`, `customer_id`, `quantity`, `unit_price` and `discount`.
- Transform the data by calculating `net_sales = (quantity * unit_price) - discount`.
- Validate that `transaction_id` is not null, `quantity > 0` and `unit_price >= 0`.
- Remove duplicate transactions based on `transaction_id`.
- Write validated records to an AWS S3 staging location in Parquet format.
- Use the existing database connection and logging utilities from `src/common/`.
- Log the number of extracted, processed, rejected and loaded records.
- Handle database connection and processing errors appropriately.

Include type hints, docstrings and appropriate exception handling. Create pytest unit tests covering the transformation and validation logic.

Do not hardcode credentials or configuration values. Follow the existing project structure and Python ETL development instructions.
```

### Why this is a good Copilot exercise

It gives Copilot specific requirements in the same way the REST API example does:

| REST API example     | Data engineering equivalent       |
| -------------------- | --------------------------------- |
| Create REST endpoint | Create ETL pipeline               |
| POST /orders         | Teradata source table             |
| JSON request body    | Source dataset schema             |
| Validate qty         | Validate transaction data         |
| db.insert()          | Existing database utilities       |
| Return 201           | Log successful pipeline execution |
| Created order ID     | Loaded record counts              |

**A useful progression for your course:**

1. Start with a simple Python ETL using a CSV source and CSV destination.
2. Introduce Teradata as the source.
3. Add transformation and data quality validation.
4. Introduce incremental processing.
5. Move the destination to S3 and Parquet.
6. Modernise the pipeline using AWS Glue and Iceberg.

This gradually teaches students to use Copilot to develop real ETL solutions rather than simply generate isolated Python scripts.