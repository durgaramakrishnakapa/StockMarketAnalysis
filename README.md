# Stock Market Analysis

A simple Python project that downloads historical stock data for 5 major Indian stocks and analyzes them using charts and statistics.

## Stocks Covered

- RELIANCE.NS
- TCS.NS
- INFY.NS
- HDFCBANK.NS
- ICICIBANK.NS

Data range: **2019 to 2024**

---

## Setup

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## How It Works

### 1. Download Data — `download.py`

Downloads historical closing prices for all 5 stocks using `yfinance` and saves each one as a separate CSV file inside the `data/` folder.

```bash
python download.py
```

This creates files like:
```
data/RELIANCE_NS.csv
data/TCS_NS.csv
data/INFY_NS.csv
data/HDFCBANK_NS.csv
data/ICICIBANK_NS.csv
```

---

### 2. Analyze & Visualize — `stock_analysis.py`

Loads the CSVs and generates all the charts below.

```bash
python stock_analysis.py
```

---

## Charts

### Stock Market Dashboard
Shows stock price comparison, daily returns, and correlation heatmap all in one view.

![Dashboard](images/dashboard.png)

---

### Stock Correlation Heatmap
Shows how closely the stocks move together. A value close to 1 means they move in the same direction, close to 0 means they are less related.

![Correlation Heatmap](images/correlation_heatmap.png)

---

### Risk vs Average Returns
Left chart shows the average daily return for each stock. Right chart shows the risk (how much the returns fluctuate). Higher risk means more ups and downs.

![Risk and Average Returns](images/risk_avg_returns.png)

---

### Reliance Moving Averages + Average Returns
Top chart shows Reliance stock price with 50-day and 200-day moving averages. When MA50 crosses above MA200 it is generally a buy signal. Bottom chart shows average daily returns across all stocks.

![Moving Averages and Average Returns](images/ma_avg_returns.png)

---

### Portfolio Summary
Assumes equal weight (20% each) across all 5 stocks and calculates the overall portfolio return and risk.

![Portfolio Summary](images/portfolio_summary.png)

---

## Project Structure

```
StockMarketAnalysis/
├── download.py          # Downloads stock data and saves to CSV
├── stock_analysis.py    # Loads data and generates all charts
├── requirements.txt     # Python dependencies
├── data/                # CSV files for each stock
└── images/              # All generated chart images
```

---

## Libraries Used

| Library | Purpose |
|---|---|
| yfinance | Download stock data |
| pandas | Data manipulation |
| numpy | Numerical calculations |
| matplotlib | Plotting charts |
| seaborn | Styled visualizations |
