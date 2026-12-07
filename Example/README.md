# Example Copilot with ETL

The goal is not to build a production data platform. The goal is to create enough code, data, and defects that students can use:

- Copilot Chat
- Agent Mode
- Edits
- Test generation
- Refactoring
- Debugging
- Documentation generation
- copilot-instructions.md
- Issue-to-PR workflows

## Repository structure

```
./
├── .github
│   ├── copilot-instructions.md
│   ├── ISSUE_TEMPLATE.md
├── README.md
├── data/
│   ├── customers.csv
│   ├── opportunities.csv
│   └── products.csv
├── src/
│   ├── etl.py
│   ├── metrics.py
│   ├── validation.py
│   └── report.py
├── tests/
│    └── test_metrics.py
└── docs/
       └── business_requirements.md 
```

## Sample Business Scenario

Sales leadership wants answers to:

- Revenue by product
- Revenue by customer segment
- Win rate
- Average deal size
- Top customers

The code works but has typical problems:

- poor naming
- duplicated logic
- missing tests
- weak validation
- inadequate logging
- no documentation

## Sample Data

Located in the **data** folder;

- [customers.csv](data/customers.csv)
- [opportunities.csv](data/opportunities.csv)

## Intentionally Imperfect ETL

Source [src/etl.py](src/etl.py)

### Exercise

1. Add logging.
2. Add error handling.
3. Generate type hints.
4. Refactor for maintainability.
5. Create unit tests.

### Improve the Metrics Module

Source: [src/metics.py](src/metrics.py)

Requirements:
- optimize
- refactor
- document
- test

## Validation Module

Source: [src/validation.py](src/validation.py)

### Improve validation.

Requirements:
- Check required columns
- Check null values
- Return detailed errors
- Generate tests

## Buggy Report Module

### Improve [report.py](src/report.py)

**Inject some defects:**

```python
summary["avg_revenue"] = summary["revenue"] / len(df)
```

**Business asks for:**

- Average revenue per won deal

**Developer implemented:**

- Average revenue per opportunity

## Existing Business Requirements

Source: [docs/business_requirements.md](docs/business_requirements.md)

### Sales Analytics Requirements

Metrics Required

1. Total Revenue
2. Win Rate
3. Average Won Deal Size
4. Revenue by Product
5. Revenue by Customer Segment

Only Won opportunities contribute
to revenue calculations.

**Example**

@docs business_requirements.md

Review the implementation and identify any violations of the business rules.

## Copilot instructions

Source: [.github/copilot-instructions.md](.github/copilot-instructions.md)

The instructions Copilot must follow when creating code through using the agent.

### Example Issues for Agent Mode

1. Add revenue by customer segment.
2. Generate pytest coverage for all metrics.
3. Refactor metrics.py to remove duplicated logic.
4. Create Markdown documentation for the ETL process.
5. Improve error handling in etl.py.