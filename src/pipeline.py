import argparse
from pathlib import Path

import pandas as pd
import yaml

from data_loader import generate_price_data
from factors import compute_factors
from backtest import run_backtest
from evaluate import compute_performance


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description="Quant equity factor research pipeline.")
    parser.add_argument(
        "--config",
        required=True,
        help="Path to YAML configuration file.",
    )
    return parser.parse_args()


def load_config(path: str) -> dict:
    """Load YAML configuration from disk."""
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration not found: {config_path}")
    with config_path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def main() -> None:
    args = parse_args()
    config = load_config(args.config)

    tickers = config.get("tickers", [])
    start_date = pd.Timestamp(config.get("start_date"))
    end_date = pd.Timestamp(config.get("end_date"))
    seed = config.get("seed")

    if not tickers:
        raise ValueError("Config must provide a non-empty ticker universe.")
    if pd.isna(start_date) or pd.isna(end_date):
        raise ValueError("Config must provide valid ISO start_date and end_date.")

    # Generate synthetic close prices to mimic a basic market data feed.
    prices = generate_price_data(
        tickers=tickers,
        start_date=start_date,
        end_date=end_date,
        seed=seed,
    )

    # Build factor panel used to rank securities for allocation decisions.
    factor_panel = compute_factors(prices)

    # Execute a simple top-1 strategy using the factor scores.
    backtest_results = run_backtest(prices, factor_panel)

    # Summarize portfolio performance over the evaluation window.
    performance = compute_performance(backtest_results["returns"])

    print("=== Quant Equity Factor Engine ===")
    print(f"Universe: {', '.join(tickers)}")
    print(f"Period: {start_date.date()} → {end_date.date()}")
    print()
    print("Performance Summary")
    for key, value in performance.items():
        print(f"- {key}: {value:.4f}")


if __name__ == "__main__":
    main()

