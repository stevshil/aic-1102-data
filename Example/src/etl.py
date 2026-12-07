# This code is intentionally imperfect ETL
import pandas as pd


def load_data():
    customers = pd.read_csv("data/customers.csv")
    opps = pd.read_csv("data/opportunities.csv")

    result = customers.merge(
        opps,
        on="customer_id"
    )

    return result


if __name__ == "__main__":
    print(load_data().head())