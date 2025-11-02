from typing import Iterable, Optional

import numpy as np
import pandas as pd


def generate_price_data(
    tickers: Iterable[str],
    start_date: pd.Timestamp,
    end_date: pd.Timestamp,
    seed: Optional[int] = None,
    daily_drift: float = 0.0005,
    daily_volatility: float = 0.02,
) -> pd.DataFrame:
    """
    Generate synthetic close prices using a simple geometric random walk model.

    The routine assumes business-day frequency and injects a small drift plus
    Gaussian noise to deliver reasonably realistic price paths for testing.
    """
    index = pd.bdate_range(start_date, end_date)
    if index.empty:
        raise ValueError("No business days in the requested window.")

    rng = np.random.default_rng(seed)
    n_days = len(index)
    tickers = list(tickers)

    prices = pd.DataFrame(index=index, columns=tickers, dtype=float)

    for ticker in tickers:
        # Draw daily returns around a small positive drift to mimic equity growth.
        random_returns = rng.normal(loc=daily_drift, scale=daily_volatility, size=n_days)
        price_path = 100 * np.cumprod(1 + random_returns)
        prices[ticker] = price_path

    return prices

