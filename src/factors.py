import pandas as pd


def compute_factors(
    prices: pd.DataFrame,
    momentum_window: int = 5,
    volatility_window: int = 5,
) -> pd.DataFrame:
    """
    Derive factor panel including short-term momentum and realized volatility.

    Returns a DataFrame with a factor name level followed by ticker columns so
    downstream components can easily reference individual factor slices.
    """
    prices = prices.sort_index()
    returns = prices.pct_change()

    # Momentum approximates recent relative strength; volatility penalizes choppier series.
    momentum = prices.pct_change(momentum_window)
    volatility = returns.rolling(volatility_window).std()

    factor_panel = pd.concat(
        {
            f"momentum_{momentum_window}d": momentum,
            f"volatility_{volatility_window}d": volatility,
        },
        axis=1,
    )

    return factor_panel

