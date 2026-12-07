"""Local MCP server exposing read-only sales analytics from the CSV fixtures."""

from mcp.server.fastmcp import FastMCP

from sales_data import (
    DATA_DIR,
    get_revenue_by_product,
    get_revenue_by_segment,
    get_sales_metrics,
    load_sales_database,
)

server = FastMCP("sales-analytics-local")
database = load_sales_database()


@server.tool()
def sales_metrics() -> dict[str, float | int]:
    """Return total won revenue, win rate, average won deal size, and counts."""
    return get_sales_metrics(database)


@server.tool()
def revenue_by_segment() -> list[dict[str, str | float]]:
    """Return total won revenue for each customer segment."""
    return get_revenue_by_segment(database)


@server.tool()
def revenue_by_product() -> list[dict[str, str | float]]:
    """Return total won revenue by product, including products without sales."""
    return get_revenue_by_product(database)


@server.resource("sales://business-requirements")
def business_requirements() -> str:
    """Expose the project's business rules as MCP resource context."""
    requirements_path = DATA_DIR.parent / "docs" / "business_requirements.md"
    return requirements_path.read_text(encoding="utf-8")


@server.resource("sales://data-dictionary")
def data_dictionary() -> str:
    """Describe the local SQLite tables and their CSV sources."""
    return (
        "customers(customer_id, customer_name, segment) comes from customers.csv.\n"
        "opportunities(opportunity_id, customer_id, product, revenue, status) "
        "comes from opportunities.csv.\n"
        "products(product, category) comes from products.csv.\n"
        "Revenue metrics include Won opportunities only. Win rate is Won "
        "opportunities divided by all opportunities."
    )


@server.prompt()
def review_sales_performance() -> str:
    """Ask the agent to analyze sales metrics using the local MCP tools."""
    return (
        "Read the sales://business-requirements and sales://data-dictionary "
        "resources, then use sales_metrics, revenue_by_segment, and "
        "revenue_by_product. Summarize the results for Sales leadership. "
        "Call out the Won-only revenue rule and distinguish it from win rate."
    )


if __name__ == "__main__":
    server.run(transport="stdio")
