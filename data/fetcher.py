import yfinance as yf
import pandas as pd


def fetch_ohlcv(ticker: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    """Fetch OHLCV data from Yahoo Finance."""
    df = yf.download(ticker, period=period, interval=interval, progress=False)
    df.dropna(inplace=True)
    return df


def fetch_multiple(tickers: list, period: str = "6mo") -> dict:
    return {t: fetch_ohlcv(t, period) for t in tickers}
