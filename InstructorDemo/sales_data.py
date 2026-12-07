"""Load the local sales CSV files into a read-only SQLite database."""

import csv
import sqlite3
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"

_REQUIRED_COLUMNS = {
    "customers.csv": {"customer_id", "customer_name", "segment"},
    "opportunities.csv": {
        "opportunity_id",
        "customer_id",
        "product",
        "revenue",
        "status",
    },
    "products.csv": {"product", "category"},
}


def _read_rows(data_dir: Path, filename: str) -> list[dict[str, str]]:
    path = data_dir / filename
    with path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        columns = set(reader.fieldnames or ())
        missing_columns = _REQUIRED_COLUMNS[filename] - columns
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"{filename} is missing required columns: {missing}")
        return list(reader)


def load_sales_database(data_dir: Path = DATA_DIR) -> sqlite3.Connection:
    """Load the supplied CSV files into an in-memory, query-only database."""
    customers = _read_rows(data_dir, "customers.csv")
    opportunities = _read_rows(data_dir, "opportunities.csv")
    products = _read_rows(data_dir, "products.csv")

    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript(
        """
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL,
            segment TEXT NOT NULL
        );
        CREATE TABLE opportunities (
            opportunity_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            product TEXT NOT NULL,
            revenue REAL NOT NULL,
            status TEXT NOT NULL
        );
        CREATE TABLE products (
            product TEXT PRIMARY KEY,
            category TEXT NOT NULL
        );
        """
    )
    connection.executemany(
        "INSERT INTO customers VALUES (?, ?, ?)",
        [
            (int(row["customer_id"]), row["customer_name"], row["segment"])
            for row in customers
        ],
    )
    connection.executemany(
        "INSERT INTO opportunities VALUES (?, ?, ?, ?, ?)",
        [
            (
                int(row["opportunity_id"]),
                int(row["customer_id"]),
                row["product"],
                float(row["revenue"]),
                row["status"],
            )
            for row in opportunities
        ],
    )
    connection.executemany(
        "INSERT INTO products VALUES (?, ?)",
        [(row["product"], row["category"]) for row in products],
    )
    connection.execute("PRAGMA query_only = ON")
    return connection


def get_sales_metrics(connection: sqlite3.Connection) -> dict[str, float | int]:
    """Return revenue, win rate, and average won deal size."""
    row = connection.execute(
        """
        SELECT
            COUNT(*) AS opportunity_count,
            SUM(CASE WHEN status = 'Won' THEN 1 ELSE 0 END) AS won_count,
            COALESCE(SUM(CASE WHEN status = 'Won' THEN revenue ELSE 0 END), 0)
                AS total_revenue,
            AVG(CASE WHEN status = 'Won' THEN revenue END)
                AS average_won_deal_size
        FROM opportunities
        """
    ).fetchone()
    opportunity_count = row["opportunity_count"]
    won_count = row["won_count"] or 0
    return {
        "total_revenue": float(row["total_revenue"]),
        "win_rate": won_count / opportunity_count if opportunity_count else 0.0,
        "average_won_deal_size": float(row["average_won_deal_size"] or 0),
        "opportunity_count": opportunity_count,
        "won_count": won_count,
    }


def get_revenue_by_segment(
    connection: sqlite3.Connection,
) -> list[dict[str, str | float]]:
    """Return won revenue grouped by customer segment."""
    rows = connection.execute(
        """
        SELECT
            customers.segment,
            COALESCE(
                SUM(CASE WHEN opportunities.status = 'Won'
                    THEN opportunities.revenue ELSE 0 END),
                0
            ) AS revenue
        FROM customers
        LEFT JOIN opportunities USING (customer_id)
        GROUP BY customers.segment
        ORDER BY revenue DESC, customers.segment
        """
    )
    return [
        {"segment": row["segment"], "revenue": float(row["revenue"])}
        for row in rows
    ]


def get_revenue_by_product(
    connection: sqlite3.Connection,
) -> list[dict[str, str | float]]:
    """Return won revenue grouped by product, including products with no sales."""
    rows = connection.execute(
        """
        SELECT
            products.product,
            COALESCE(
                SUM(CASE WHEN opportunities.status = 'Won'
                    THEN opportunities.revenue ELSE 0 END),
                0
            ) AS revenue
        FROM products
        LEFT JOIN opportunities USING (product)
        GROUP BY products.product
        ORDER BY revenue DESC, products.product
        """
    )
    return [
        {"product": row["product"], "revenue": float(row["revenue"])}
        for row in rows
    ]
