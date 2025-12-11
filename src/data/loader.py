"""Data loading and validation utilities."""

from pathlib import Path
from typing import Dict, Iterable, Optional

import pandas as pd


def load_csv_with_validation(
    filepath: str,
    required_columns: Optional[Iterable[str]] = None,
    dtypes: Optional[Dict[str, str]] = None,
) -> pd.DataFrame:
    """Load a CSV file and optionally validate its schema.

    Parameters
    ----------
    filepath:
        Path to the CSV file.
    required_columns:
        Columns that must be present in the dataset.
    dtypes:
        Optional mapping of column names to dtypes.

    Returns
    -------
    pd.DataFrame
        Loaded DataFrame.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    ValueError
        If any required columns are missing.
    """

    file_path = Path(filepath)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    df = pd.read_csv(file_path, dtype=dtypes)

    if required_columns:
        missing = set(required_columns) - set(df.columns)
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    print(f"✓ Loaded {filepath}")
    print(f"  Shape: {df.shape}")
    print(f"  Memory: {df.memory_usage().sum() / 1024**2:.2f} MB")

    return df


def get_data_summary(df: pd.DataFrame) -> dict:
    """Generate a concise summary of a DataFrame."""

    return {
        "shape": df.shape,
        "columns": list(df.columns),
        "dtypes": df.dtypes.to_dict(),
        "missing_pct": (df.isnull().sum() / len(df) * 100).to_dict(),
        "duplicate_rows": df.duplicated().sum(),
        "numeric_summary": df.describe().to_dict(),
    }
