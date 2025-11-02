from typing import Dict, Union

import pandas as pd


def run_backtest(
    prices: pd.DataFrame,
    factors: pd.DataFrame,
) -> Dict[str, Union[pd.DataFrame, pd.Series]]:
    """
    Execute a long-only strategy that holds the top-ranked symbol each day.

    Ranking is based on momentum less volatility, encouraging strong and stable
    performers. The position initiated on day *t* earns returns on day *t+1*.
    """
    momentum_name = next(
        name for name in factors.columns.get_level_values(0).unique() if "momentum" in name
    )
    volatility_name = next(
        name for name in factors.columns.get_level_values(0).unique() if "volatility" in name
    )

    momentum_scores = factors[momentum_name]
    volatility_scores = factors[volatility_name]

    # Combine signals into a composite score with a simple risk penalty.
    composite_score = momentum_scores - volatility_scores
    composite_score = composite_score.dropna(how="all")

    aligned_prices = prices.loc[composite_score.index]
    returns = aligned_prices.pct_change()

    # Generate a 1-hot weight vector for the best-scoring symbol each day.
    ranks = composite_score.rank(axis=1, method="first", ascending=False)
    weights = (ranks == 1).astype(float)

    # Shift weights forward to represent next-day performance after rebalancing.
    strategy_returns = (weights.shift().fillna(0) * returns).sum(axis=1)
    strategy_returns = strategy_returns.loc[composite_score.index]

    return {
        "score": composite_score,
        "weights": weights,
        "returns": strategy_returns,
    }

