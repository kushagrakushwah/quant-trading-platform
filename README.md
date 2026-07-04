# Quantitative Finance & Trading Strategy Platform

Fetches, cleans, and analyzes financial market data (equities, forex) using Python and Yahoo Finance API. Includes technical indicators, backtesting engine, and a real-time dashboard.

## Features
- Data ingestion from Yahoo Finance & forex feeds
- Technical indicators: Moving Averages, RSI, MACD
- Buy/Hold/Sell signal generation
- Backtesting engine with performance metrics
- Real-time dashboard via FastAPI + WebSockets

## Tech Stack
Python · Pandas · NumPy · FastAPI · WebSockets · Next.js · Docker

## Setup
```bash
pip install -r requirements.txt
python main.py
```

## API
`GET /api/signals?ticker=AAPL` — returns latest signals  
`WS  /ws/dashboard`           — live KPI stream
