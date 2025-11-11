"""Data loading utilities for the EMA crossover project."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd


def load_price_data(csv_path: str | Path, price_column: str = "close", date_column: Optional[str] = None) -> pd.Series:
    """Load price data from a CSV file.

    Parameters
    ----------
    csv_path:
        Path to the CSV file containing historical price data.
    price_column:
        Name of the column containing price values used for EMA calculation.
    date_column:
        Optional column to parse as the datetime index. If provided, the column
        will be parsed as dates and set as the index of the resulting series.

    Returns
    -------
    pandas.Series
        Series of price data sorted by index and without missing values.
    """

    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Price data not found at: {path}")

    data_frame = pd.read_csv(path)

    if date_column:
        data_frame[date_column] = pd.to_datetime(data_frame[date_column])
        data_frame = data_frame.set_index(date_column)
        data_frame = data_frame.sort_index()

    if price_column not in data_frame.columns:
        raise ValueError(
            f"Column '{price_column}' not found in CSV. Available columns: {list(data_frame.columns)}"
        )

    price_series = data_frame[price_column].astype(float)
    return price_series.dropna()
