"""Exponential moving average utilities."""

from __future__ import annotations

import pandas as pd


def calculate_ema(prices: pd.Series, window: int) -> pd.Series:
    """Calculate the exponential moving average for a given price series."""

    if window <= 0:
        raise ValueError("Window size must be positive")

    return prices.ewm(span=window, adjust=False).mean()
