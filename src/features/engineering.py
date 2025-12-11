"""Feature engineering helpers."""

from typing import Iterable, Optional

import pandas as pd


def create_ratio_features(
    df: pd.DataFrame, numerators: Iterable[str], denominators: Iterable[str]
) -> pd.DataFrame:
    """Create ratio features for specified numerator and denominator columns."""

    result = df.copy()
    for num in numerators:
        for denom in denominators:
            if num in result.columns and denom in result.columns:
                with pd.option_context("mode.use_inf_as_na", True):
                    result[f"{num}_to_{denom}_ratio"] = result[num] / result[denom]
    return result


def standardize_column_names(df: pd.DataFrame, prefix: Optional[str] = None) -> pd.DataFrame:
    """Standardize column names to lowercase snake_case with optional prefix."""

    rename_map = {
        col: col.strip().lower().replace(" ", "_").replace("-", "_") for col in df.columns
    }
    result = df.rename(columns=rename_map)
    if prefix:
        result = result.add_prefix(f"{prefix}_")
    return result
