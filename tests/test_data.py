"""Tests for data loader utilities."""

import pandas as pd

from src.data.loader import get_data_summary


def test_get_data_summary_returns_expected_keys():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})

    summary = get_data_summary(df)

    assert set(summary.keys()) == {
        "shape",
        "columns",
        "dtypes",
        "missing_pct",
        "duplicate_rows",
        "numeric_summary",
    }
    assert summary["shape"] == (3, 2)
