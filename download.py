import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

stocks = ['RELIANCE.NS','TCS.NS','INFY.NS','HDFCBANK.NS','ICICIBANK.NS']

raw = yf.download(stocks, start="2019-01-01", end="2024-01-01")
data = raw['Close'] if 'Close' in raw.columns else raw['Adj Close']

print(data.head())

import os
os.makedirs("data", exist_ok=True)

for stock in stocks:
    data[stock].to_csv(f"data/{stock.replace('.', '_')}.csv", header=True)
    print(f"Saved: data/{stock.replace('.', '_')}.csv")