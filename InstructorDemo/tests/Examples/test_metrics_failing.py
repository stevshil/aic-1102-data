import pandas as pd

from src.metrics import total_revenue
from src.metrics import win_rate


def test_total_revenue_only_counts_won_opportunities():
    df = pd.DataFrame([
        {"revenue": 100, "status": "Won"},
        {"revenue": 50, "status": "Lost"},
        {"revenue": 25, "status": "Won"},
    ])

    assert total_revenue(df) == 125

# Fails because the initial implementation:
# return df["revenue"].sum()
# Returns 175