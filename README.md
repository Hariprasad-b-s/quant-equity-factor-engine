# Quant Equity Factor Engine

This project scaffolds a compact factor research workflow for equity instruments. It synthesizes price series, computes momentum and volatility factors, runs a simple top-ranked long strategy, and reports headline performance statistics.

## Project Layout

- `src/pipeline.py` — CLI entry point coordinating the full pipeline.
- `src/data_loader.py` — builds synthetic OHLCV data with drift and Gaussian noise.
- `src/factors.py` — derives 5-day momentum and 5-day rolling volatility per ticker.
- `src/backtest.py` — executes a daily-rebalanced long-only strategy on the highest-ranked factor.
- `src/evaluate.py` — aggregates return and risk metrics including CAGR, volatility, Sharpe, and maximum drawdown.
- `configs/sample.yaml` — sample configuration describing the universe and evaluation window.
- `data/`, `reports/` — reserved for downstream artifacts such as cached data or generated figures.

## Getting Started

1. (Optional) Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the end-to-end pipeline:

   ```bash
   python src/pipeline.py --config configs/sample.yaml
   ```

The script logs progress through the stages and prints evaluation statistics to the console.

## Configuration Overview

The YAML configuration controls:

- `start_date`, `end_date` — inclusive ISO dates for the study period.
- `tickers` — equity tickers to simulate.
- `seed` — optional RNG seed for reproducible synthetic data.

Extend the schema with additional knobs (e.g., risk-free rates, position caps) and thread them through the pipeline as needed.

## Extending the Engine

- Replace the synthetic loader with real market data ingestion in `src/data_loader.py`.
- Add multi-factor models or anomaly detection inside `src/factors.py`.
- Enhance the backtest with transaction costs, turnover constraints, or portfolio analytics.
- Persist analytics to `reports/` or integrate visualization notebooks for deeper inspection.

