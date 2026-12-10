# 2.4.1 Plan -> Execute -> Iterate in Practice

## Step 1; Plan


### Generic Data Analyst

```text
I need to add data quality validation to a customer sales dataset before it is loaded into our reporting environment. Before writing any code, outline what validation checks are needed and where each check should be performed in the data workflow.
```

### Data Engineer (ETL)

```text
I need to add validation logic to an ETL pipeline that loads customer data from source systems into a data warehouse. Before writing any code, outline what data quality checks are needed and at which stage of the pipeline each validation should occur.
```

### SQL-Focused

```text
I need to update a SQL transformation that creates a customer summary table. Before writing any SQL, outline what validation checks should be applied to the source data and where each check should occur within the transformation process.
```

### Python Data Processing

```text
I need to add data validation to a Python script that processes daily CSV files and loads them into a reporting database. Before writing any code, outline the required validation rules and identify where each validation should be implemented in the workflow.
```

### Power BI

```text
I need to build a new customer retention KPI in Power BI. Before creating any DAX measures, outline the business rules, data validation requirements, and model dependencies that should be reviewed to ensure accurate results.
```

### SageMaker / Machine Learning

```text
I need to add feature validation to a SageMaker training pipeline. Before writing any code, outline the data quality checks that should be performed on the input features and identify where each validation should occur before model training begins.
```

## Step 2; Execute

ETL example

```text
Implement the null-value validation for the customer_id field identified in step 1. Reject records where customer_id is null, log the validation failure, and route the rejected records to the error dataset. Don't make any other changes to the pipeline yet.
```

## Step 3; Iterate

```text
The null-value validation for customer_id is working, but it doesn't detect blank or whitespace-only values. Update the existing validation rule to handle those cases as well. Keep the logging and error-handling approach consistent with the current implementation.
```