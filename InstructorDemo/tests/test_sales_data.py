import csv
import sqlite3
import tempfile
import unittest
from pathlib import Path

from sales_data import (
    get_revenue_by_product,
    get_revenue_by_segment,
    get_sales_metrics,
    load_sales_database,
)


class SalesDataTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp_dir.name)
        self._write_csv(
            "customers.csv",
            ["customer_id", "customer_name", "segment"],
            [["1", "Acme", "Enterprise"], ["2", "Northwind", "SMB"]],
        )
        self._write_csv(
            "opportunities.csv",
            ["opportunity_id", "customer_id", "product", "revenue", "status"],
            [
                ["10", "1", "Analytics", "120", "Won"],
                ["11", "2", "Reporting", "80", "Lost"],
                ["12", "2", "Analytics", "60", "Won"],
            ],
        )
        self._write_csv(
            "products.csv",
            ["product", "category"],
            [
                ["Analytics", "Software"],
                ["Reporting", "Software"],
                ["Cloud", "Platform"],
            ],
        )
        self.connection = load_sales_database(self.data_dir)

    def tearDown(self) -> None:
        self.connection.close()
        self.temp_dir.cleanup()

    def _write_csv(
        self, filename: str, headers: list[str], rows: list[list[str]]
    ) -> None:
        with (self.data_dir / filename).open(
            "w", newline="", encoding="utf-8"
        ) as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(headers)
            writer.writerows(rows)

    def test_metrics_use_won_revenue_and_all_opportunities_for_win_rate(self) -> None:
        self.assertEqual(
            get_sales_metrics(self.connection),
            {
                "total_revenue": 180.0,
                "win_rate": 2 / 3,
                "average_won_deal_size": 90.0,
                "opportunity_count": 3,
                "won_count": 2,
            },
        )

    def test_segment_and_product_breakdowns_exclude_lost_revenue(self) -> None:
        self.assertEqual(
            get_revenue_by_segment(self.connection),
            [
                {"segment": "Enterprise", "revenue": 120.0},
                {"segment": "SMB", "revenue": 60.0},
            ],
        )
        self.assertEqual(
            get_revenue_by_product(self.connection),
            [
                {"product": "Analytics", "revenue": 180.0},
                {"product": "Cloud", "revenue": 0.0},
                {"product": "Reporting", "revenue": 0.0},
            ],
        )

    def test_database_rejects_writes(self) -> None:
        with self.assertRaises(sqlite3.OperationalError):
            self.connection.execute("DELETE FROM customers")

    def test_empty_opportunity_data_returns_zero_metrics(self) -> None:
        self.connection.close()
        self._write_csv(
            "opportunities.csv",
            ["opportunity_id", "customer_id", "product", "revenue", "status"],
            [],
        )
        self.connection = load_sales_database(self.data_dir)
        self.assertEqual(
            get_sales_metrics(self.connection),
            {
                "total_revenue": 0.0,
                "win_rate": 0.0,
                "average_won_deal_size": 0.0,
                "opportunity_count": 0,
                "won_count": 0,
            },
        )

    def test_missing_required_column_is_reported(self) -> None:
        self.connection.close()
        self._write_csv(
            "customers.csv",
            ["customer_id", "customer_name"],
            [["1", "Acme"]],
        )
        with self.assertRaisesRegex(ValueError, "segment"):
            load_sales_database(self.data_dir)

    def test_supplied_dataset_matches_the_instructor_answer_card(self) -> None:
        connection = load_sales_database()
        try:
            self.assertEqual(
                get_sales_metrics(connection),
                {
                    "total_revenue": 64000.0,
                    "win_rate": 0.8,
                    "average_won_deal_size": 16000.0,
                    "opportunity_count": 5,
                    "won_count": 4,
                },
            )
            self.assertEqual(
                get_revenue_by_segment(connection),
                [
                    {"segment": "Enterprise", "revenue": 37000.0},
                    {"segment": "MidMarket", "revenue": 18000.0},
                    {"segment": "SMB", "revenue": 9000.0},
                ],
            )
            self.assertEqual(
                get_revenue_by_product(connection),
                [
                    {"product": "Analytics", "revenue": 25000.0},
                    {"product": "Reporting", "revenue": 21000.0},
                    {"product": "DataPlatform", "revenue": 18000.0},
                ],
            )
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
