import pandas as pd

from src.report import build_summary


def test_empty_dataset_does_not_crash():

    df = pd.DataFrame()

    summary = build_summary(df)

    assert summary["revenue"] == 0

# Potential divide-by-zero bug