import pandas as pd


def backtest(df: pd.DataFrame, initial_capital: float = 10_000.0) -> dict:
    """Simple long-only backtesting engine."""
    cash, shares = initial_capital, 0.0
    trades = []

    for _, row in df.iterrows():
        price = float(row["Close"])
        sig   = row.get("signal", "hold")
        if sig == "buy" and cash >= price:
            qty    = cash // price
            cash  -= qty * price
            shares += qty
            trades.append({"action": "buy", "price": price, "qty": qty})
        elif sig == "sell" and shares > 0:
            cash  += shares * price
            trades.append({"action": "sell", "price": price, "qty": shares})
            shares = 0

    final_value = cash + shares * float(df["Close"].iloc[-1])
    return {
        "initial_capital": initial_capital,
        "final_value":     round(final_value, 2),
        "return_pct":      round((final_value - initial_capital) / initial_capital * 100, 2),
        "total_trades":    len(trades),
        "trades":          trades,
    }
