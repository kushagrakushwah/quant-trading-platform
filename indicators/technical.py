import pandas as pd
import ta


def add_moving_averages(df: pd.DataFrame, short: int = 20, long: int = 50) -> pd.DataFrame:
    df[f"SMA_{short}"] = ta.trend.sma_indicator(df["Close"], window=short)
    df[f"SMA_{long}"]  = ta.trend.sma_indicator(df["Close"], window=long)
    df["EMA_12"]       = ta.trend.ema_indicator(df["Close"], window=12)
    return df


def add_rsi(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
    df["RSI"] = ta.momentum.rsi(df["Close"], window=period)
    return df


def add_macd(df: pd.DataFrame) -> pd.DataFrame:
    macd = ta.trend.MACD(df["Close"])
    df["MACD"]        = macd.macd()
    df["MACD_signal"] = macd.macd_signal()
    df["MACD_diff"]   = macd.macd_diff()
    return df


def generate_signals(df: pd.DataFrame) -> pd.DataFrame:
    df = add_moving_averages(df)
    df = add_rsi(df)
    df = add_macd(df)
    df["signal"] = "hold"
    buy  = (df["SMA_20"] > df["SMA_50"]) & (df["RSI"] < 70)
    sell = (df["SMA_20"] < df["SMA_50"]) & (df["RSI"] > 30)
    df.loc[buy,  "signal"] = "buy"
    df.loc[sell, "signal"] = "sell"
    return df
