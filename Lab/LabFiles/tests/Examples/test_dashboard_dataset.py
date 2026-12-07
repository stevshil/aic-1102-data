import pandas as pd

from src.dashboard_dataset import create_dashboard_dataset


def test_customer_segment_is_present():

    df = pd.DataFrame([
        {
            "customer_id": 1,
            "customer_name": "Acme"
        }
    ])

    result = create_dashboard_dataset(df)

    assert "segment" in result.columns

