# 7.3.4 What a Tool Declaration Looks Like

For your Data & Analytics project, a good equivalent would be a tool declaration that allows Copilot to execute **read-only SQL queries against your Teradata data warehouse**.

In MCP, tools are declared by the MCP server, rather than normally being defined directly in the VS Code `mcp.json` configuration.

## Example: Teradata query tool

Imagine creating an MCP server that exposes a tool called `query_teradata`.

**Tool declaration:**

```json
{
  "name": "query_teradata",
  "description": "Execute a read-only SQL query against the Teradata data warehouse. Use this tool to explore datasets, inspect records and investigate data issues. Only SELECT queries are permitted.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": {
        "type": "string",
        "description": "The SQL SELECT query to execute."
      },
      "database": {
        "type": "string",
        "description": "The Teradata database containing the tables."
      },
      "limit": {
        "type": "integer",
        "description": "Maximum number of rows to return.",
        "default": 100
      }
    },
    "required": [
      "query",
      "database"
    ]
  }
}
```

## Other useful tool declarations for your environment

Here are three more examples of tools that could be exposed through MCP servers.

### 1. Inspect an ETL pipeline

```json
{
  "name": "inspect_etl_pipeline",
  "description": "Inspect a Python ETL pipeline and return its extraction, transformation and loading logic.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "file_path": {
        "type": "string",
        "description": "Path to the Python ETL file."
      }
    },
    "required": ["file_path"]
  }
}
```

### 2. Query AWS Athena

```json
{
  "name": "query_athena",
  "description": "Execute a read-only SQL query against AWS Athena to explore curated analytical datasets.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": {
        "type": "string",
        "description": "SQL SELECT query to execute."
      },
      "database": {
        "type": "string",
        "description": "AWS Glue Data Catalog database."
      },
      "workgroup": {
        "type": "string",
        "description": "Athena workgroup to use."
      }
    },
    "required": ["query", "database"]
  }
}
```

### 3. Inspect an Iceberg table

```json
{
  "name": "describe_iceberg_table",
  "description": "Retrieve the schema, columns, data types and table properties of an Apache Iceberg table.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "database": {
        "type": "string"
      },
      "table": {
        "type": "string"
      }
    },
    "required": ["database", "table"]
  }
}
```

## How Copilot might use these tools

For example, you could ask:

```text
@workspace Investigate why the Sales ETL
pipeline is producing duplicate transactions.

Use the available Teradata and Athena tools
to compare the source and target datasets.

Identify the likely cause and recommend a fix.
Do not modify any data.
```

Copilot could then select the relevant MCP tools, supply their required arguments and use the returned information to help investigate the problem.

**Important distinction:** These JSON declarations describe the tools' names, descriptions and input schemas. They do not implement the tools themselves. Your MCP server must implement the corresponding functions, database connections, authentication and access controls.

For your environment, I'd start by understanding three MCP concepts:

1. **Server** – exposes capabilities to Copilot.
2. **Tools** – actions Copilot can execute, such as querying Teradata.
3. **Resources** – contextual information Copilot can read, such as database schemas, data dictionaries and ETL documentation.

Together, these could make Copilot considerably more useful as a data engineering assistant.