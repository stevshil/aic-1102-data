import pandas as pd

from src.validation import validate


def test_missing_required_column():

    df = pd.DataFrame([
        {
            "customer_id": 1,
            "revenue": 100
        }
    ])

    result = validate(df)

    assert result is False

# Initial implementation
# return len(df) > 0
# This would fail