# Example technology context file

The following is an example tailored to your Windows, Python and Teradata environment, while also considering your move towards AWS Glue and S3.

The example below would be placed in a file named `.github/python-etl.instructions.md` and would be used to provide Copilot with a consistent understanding of your environment whenever you're developing ETLs, troubleshooting Python, working with AWS or developing Power BI solutions.

---

```md

---
applyTo: "**/*.py"
---

# Python ETL Development Standards

## 1. Context

We are a Data & Analytics team within the Commercial organisation, delivering analytical solutions and actionable insights for Sales and Product teams.

Python is one of our primary languages for developing ETL pipelines, data integrations, automation and analytical processing.

Our current environment includes:
- Windows-based development workstations.
- Python-based ETL pipelines.
- Teradata as an enterprise data warehouse.
- Power BI for reporting and analytics.

We are progressively modernising our solutions using AWS, particularly:
- AWS Glue
- Amazon S3
- Amazon Athena
- Apache Iceberg
- Amazon SageMaker

## 2. General Python Standards

When generating Python code:

- Follow PEP 8 coding conventions.
- Use meaningful variable and function names.
- Prefer modular, reusable functions.
- Use type hints where practical.
- Include docstrings for functions and classes.
- Avoid unnecessary complexity and dependencies.
- Use pathlib for filesystem operations.
- Use f-strings for string formatting.
- Avoid hardcoded configuration values.

## 3. ETL Design Principles

ETL pipelines should follow a logical separation of responsibilities:

1. Extract – Retrieve data from source systems.
2. Transform – Clean, validate and transform data.
3. Load – Write the processed data to the target system.

Where appropriate:

- Separate extraction, transformation and loading logic.
- Make pipelines repeatable and safe to rerun.
- Support incremental processing where practical.
- Avoid loading unnecessary data.
- Handle nulls, duplicates and inconsistent data.
- Validate data before loading.
- Provide meaningful execution statistics.
- Consider large datasets and memory consumption.

## 4. Database Connectivity

For Teradata:

- Use established Python database connectivity libraries.
- Parameterise SQL queries.
- Avoid embedding credentials in source code.
- Use appropriate connection and cursor management.
- Consider query performance and data volumes.
- Avoid extracting entire tables when filtering is possible.

For AWS Athena:

- Use efficient SQL queries.
- Minimise unnecessary data scans.
- Consider partition pruning.
- Use appropriate file formats such as Parquet.
- Consider Iceberg table capabilities where appropriate.

## 5. Logging and Error Handling

All ETL pipelines should:

- Use Python's logging module.
- Log pipeline start and completion.
- Record processing durations.
- Log source and target record counts.
- Capture meaningful error messages.
- Handle exceptions appropriately.
- Avoid silently ignoring failures.
- Never log passwords, access tokens or sensitive credentials.

Prefer structured and consistent logging.

## 6. Configuration and Security

- Externalise environment-specific configuration.
- Never hardcode passwords or credentials.
- Use environment variables or approved secret-management solutions.
- Separate development, test and production configuration.
- Validate required configuration at startup.
- Use least-privilege access wherever possible.

## 7. Data Quality

Where appropriate, ETL pipelines should validate:

- Expected columns and data types.
- Null and missing values.
- Duplicate records.
- Primary key uniqueness.
- Unexpected record counts.
- Date and timestamp formats.
- Referential integrity.
- Business-specific validation rules.

Data quality failures should be logged and handled explicitly.

## 8. Testing

When developing ETLs:

- Use pytest for automated testing.
- Write unit tests for transformation functions.
- Test empty datasets and null values.
- Test duplicate records.
- Test invalid input data.
- Mock external database and AWS connections where appropriate.
- Include integration tests where practical.

Transformation logic should be testable independently of database connectivity.

## 9. Performance and Scalability

Consider:

- Processing large datasets efficiently.
- Avoiding unnecessary loops and repeated operations.
- Using appropriate pandas or PySpark operations.
- Processing data in batches where appropriate.
- Avoiding unnecessary memory consumption.
- Using database-side processing when more efficient.
- Supporting incremental and partition-based processing.

Do not automatically introduce distributed processing for small datasets.

## 10. Windows Development Environment

Our developers primarily work within Windows and VS Code.

Generated solutions should:

- Work within supported Windows Python environments.
- Avoid Linux-only assumptions unless targeting AWS.
- Use pathlib for cross-platform paths.
- Document required Python packages.
- Include appropriate setup instructions.
- Avoid hardcoded workstation-specific paths.

## 11. AWS Modernisation

When proposing new ETL solutions, consider AWS-native alternatives.

Preferred technologies include:

- AWS Glue for managed ETL.
- PySpark for distributed processing where appropriate.
- Amazon S3 for data storage.
- Amazon Athena for SQL-based analytics.
- Apache Iceberg for analytical table management.

When migrating existing ETLs:

- Preserve existing business logic.
- Identify differences in data types and SQL dialects.
- Consider incremental loading.
- Validate source-to-target record counts.
- Consider schema evolution.
- Ensure the new pipeline produces equivalent business results.

## 12. Copilot Response Expectations

When assisting with Python ETL development:

- Provide practical, production-oriented examples.
- Explain important design decisions.
- Identify potential performance bottlenecks.
- Highlight data quality and reliability concerns.
- Avoid unnecessary dependencies.
- Include error handling and logging.
- Prefer reusable components over duplicated code.
- Identify assumptions where requirements are unclear.

Always consider our existing Teradata environment and longer-term AWS modernisation strategy.
  
```

### How this works in VS Code

GitHub Copilot automatically applies the instructions based on the `applyTo` pattern.

**For example:**

| File | Instructions applied |
|---|---|
| sales_etl.py | Python ETL standards |
| customer_transform.py | Python ETL standards |
| load_teradata.py | Python ETL standards |
| glue_job.py | Python ETL standards |

You can make the scope more specific by changing `applyTo`.

**For example:**

```md
applyTo: "etl/**/*.py"
```


This would restrict the instructions to Python files under the `etl` directory.

The `applyTo` pattern is defined at the very top of the individual `.instructions.md` file, inside its YAML frontmatter. It isn't configured separately in VS Code.