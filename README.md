# 📈 StockIQ — Stock Market Analysis Website

A fully browser-based stock market analysis tool built with vanilla JavaScript.

## Features

| Feature | Description |
|---|---|
| **Live Stock Data** | Fetches real data via Yahoo Finance API |
| **Moving Averages** | SMA 20, SMA 50, EMA 20 overlays |
| **Linear Regression** | Trend line + future price forecast |
| **RSI Indicator** | 14-day Relative Strength Index |
| **Bollinger Bands** | 20-day, 2σ bands |
| **Daily Returns** | Histogram distribution of daily % returns |
| **Forecast Table** | Day-by-day regression price predictions |
| **Statistics** | Mean, Std Dev, R² score, Coefficient of Variation |

## How to Run

Simply open `index.html` in a browser:
```
double-click index.html
```
Or serve it locally:
```bash
python3 -m http.server 8080
# then open http://localhost:8080
```

## Technologies

- **HTML5 / CSS3** — Dark-themed responsive UI
- **JavaScript (ES6+)** — All analysis logic
- **Chart.js 4.4** — Interactive financial charts
- **Regression.js** — Linear regression computation
- **Luxon** — Date/time handling
- **Yahoo Finance API** — Real market data

## Supported Symbols

- US Stocks: `AAPL`, `TSLA`, `MSFT`, `GOOGL`, `NVDA`, `META`, etc.
- Crypto: `BTC-USD`, `ETH-USD`
- Indian Stocks: `RELIANCE.NS`, `TCS.NS`, `INFY.NS`.
