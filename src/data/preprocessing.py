"""Data preprocessing utilities."""

from typing import Iterable, Optional

import numpy as np
import pandas as pd


def handle_missing_values(df: pd.DataFrame, strategy: str = "mean") -> pd.DataFrame:
    """Fill missing values for numeric and categorical columns.

    Parameters
    ----------
    df:
        Input DataFrame.
    strategy:
        Strategy for numeric columns ("mean" or "median"). Categorical columns
        are filled with their mode.
    """

    if strategy not in {"mean", "median"}:
        raise ValueError("Strategy must be 'mean' or 'median'.")

    result = df.copy()

    numeric_cols = result.select_dtypes(include=["number"]).columns
    for col in numeric_cols:
        fill_value = result[col].mean() if strategy == "mean" else result[col].median()
        result[col] = result[col].fillna(fill_value)

    categorical_cols = result.select_dtypes(exclude=["number"]).columns
    for col in categorical_cols:
        if not result[col].empty:
            mode_value = result[col].mode(dropna=True)
            if not mode_value.empty:
                result[col] = result[col].fillna(mode_value.iloc[0])
            else:
                result[col] = result[col].fillna("Unknown")
        else:
            result[col] = result[col].fillna("Unknown")

    return result


def encode_categoricals(
    df: pd.DataFrame, columns: Optional[Iterable[str]] = None, drop_first: bool = False
) -> pd.DataFrame:
    """One-hot encode categorical columns.

    Parameters
    ----------
    df:
        Input DataFrame.
    columns:
        Columns to encode. If None, automatically detects non-numeric columns.
    drop_first:
        Whether to drop the first level to avoid collinearity.
    """

    target_cols = columns or df.select_dtypes(exclude=[np.number]).columns
    return pd.get_dummies(df, columns=target_cols, drop_first=drop_first)
