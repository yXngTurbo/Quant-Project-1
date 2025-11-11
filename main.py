"""Command line entry point for the EMA crossover backtest project."""

from __future__ import annotations

import argparse
from pathlib import Path

from quant.data import load_price_data


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="EMA crossover backtest tool")
    parser.add_argument("data", type=Path, help="Path to CSV file containing price data")
    parser.add_argument(
        "--price-column",
        default="close",
        help="Column name containing prices for EMA calculation",
    )
    parser.add_argument(
        "--date-column",
        default=None,
        help="Optional column to parse as datetime index",
    )
    parser.add_argument(
        "--short-window",
        type=int,
        default=12,
        help="Window length for the short-term EMA",
    )
    parser.add_argument(
        "--long-window",
        type=int,
        default=26,
        help="Window length for the long-term EMA",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    prices = load_price_data(args.data, price_column=args.price_column, date_column=args.date_column)
    print(
        "Loaded price series with %d records. Ready to compute EMAs (short=%d, long=%d)."
        % (len(prices), args.short_window, args.long_window)
    )


if __name__ == "__main__":
    main()
