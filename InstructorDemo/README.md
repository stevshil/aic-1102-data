# AIC-1102 Instructor Demo

This folder is a working copy of the Sales Analytics lab project for the
instructor demonstrations. The original materials in `../Lab/` are unchanged.

See [InstructorDemo.md](InstructorDemo.md) for the two-day, six-module runbook.

## Optional local MCP instructor demo

This project includes a local, read-only MCP server for demonstrating tools,
resources, and prompts against the sample sales data. It does not connect to
AWS, Power BI, or any remote service.

From this directory, install the MCP SDK with the same Python executable that
the `python` command in `.mcp.json` will launch. Select that interpreter in
VS Code as well:

```bash
python -m pip install -r requirements-mcp.txt
```

Open this directory as the VS Code workspace, review `.mcp.json`, then start
the `sales-analytics-local` server from the MCP Servers view. The server loads
the CSV fixtures into an in-memory SQLite database and exposes fixed,
read-only analytics tools. It does not accept arbitrary SQL or modify the CSV
files.

Run the MCP data tests without additional packages:

```bash
python -m unittest discover -s tests -p 'test_sales_data.py'
```