import asyncio
import json

from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

from data.fetcher import fetch_ohlcv
from indicators.technical import generate_signals
from backtester.engine import backtest

app = FastAPI(title="Quant Trading Platform")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)


@app.get("/api/signals")
def get_signals(ticker: str = "AAPL", period: str = "6mo"):
    df     = fetch_ohlcv(ticker, period)
    df     = generate_signals(df)
    latest = df.tail(5)[["Close", "RSI", "signal"]].to_dict(orient="records")
    return {"ticker": ticker, "signals": latest}


@app.get("/api/backtest")
def run_backtest(ticker: str = "AAPL", capital: float = 10_000):
    df     = fetch_ohlcv(ticker)
    df     = generate_signals(df)
    result = backtest(df, capital)
    return {"ticker": ticker, **result}


@app.websocket("/ws/dashboard")
async def ws_dashboard(websocket: WebSocket):
    await websocket.accept()
    tickers = ["AAPL", "GOOGL", "MSFT"]
    while True:
        kpis = {}
        for t in tickers:
            df  = fetch_ohlcv(t, period="5d")
            df  = generate_signals(df)
            row = df.iloc[-1]
            kpis[t] = {
                "price":  round(float(row["Close"]), 2),
                "rsi":    round(float(row["RSI"]), 2) if "RSI" in row else None,
                "signal": row.get("signal", "hold"),
            }
        await websocket.send_text(json.dumps(kpis))
        await asyncio.sleep(15)
