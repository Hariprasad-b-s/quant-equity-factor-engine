import math
from typing import Dict

import pandas as pd


def compute_performance(
    returns: pd.Series,
    periods_per_year: int = 252,
) -> Dict[str, float]:
    """
    Summarize portfolio performance with standard absolute and risk-adjusted stats.
    """
    returns = returns.dropna()
    if returns.empty:
        raise ValueError("Strategy returns are empty; nothing to evaluate.")

    cumulative = (1 + returns).cumprod()
    total_return = cumulative.iloc[-1] - 1

    num_periods = len(returns)
    num_years = num_periods / periods_per_year
    cagr = math.nan
    if num_years > 0 and total_return > -1:
        cagr = (1 + total_return) ** (1 / num_years) - 1

    annualized_vol = returns.std() * math.sqrt(periods_per_year)
    annualized_return = returns.mean() * periods_per_year
    sharpe = math.nan
    if annualized_vol > 0:
        sharpe = annualized_return / annualized_vol

    running_max = cumulative.cummax()
    drawdown = cumulative / running_max - 1
    max_drawdown = drawdown.min()

    return {
        "total_return": total_return,
        "cagr": cagr,
        "annualized_vol": annualized_vol,
        "sharpe": sharpe,
        "max_drawdown": max_drawdown,
    }

