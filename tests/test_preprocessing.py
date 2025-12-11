"""Tests for preprocessing utilities."""

import numpy as np
import pandas as pd
import pytest

from src.data.preprocessing import encode_categoricals, handle_missing_values


def test_handle_missing_values_mean_strategy():
    df = pd.DataFrame({"numeric": [1, 2, np.nan, 4], "categorical": ["A", "B", None, "A"]})

    result = handle_missing_values(df, strategy="mean")

    assert result.isnull().sum().sum() == 0
    assert result["numeric"].iloc[2] == pytest.approx(7 / 3, rel=0.01)


def test_encode_categoricals_auto_columns():
    df = pd.DataFrame({"category": ["A", "B", "A", "C"], "value": [1, 2, 3, 4]})

    result = encode_categoricals(df)

    assert set(result.columns) == {"value", "category_A", "category_B", "category_C"}
