import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import numpy as np
import os

sns.set_theme(style="darkgrid")
plt.rcParams.update({"figure.facecolor": "#1e1e2e", "axes.facecolor": "#1e1e2e",
                     "axes.labelcolor": "white", "xtick.color": "white",
                     "ytick.color": "white", "text.color": "white",
                     "axes.titlecolor": "white", "grid.color": "#3a3a5c"})

# Load all stock CSVs from data folder
data_folder = "data"
data = {}

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        stock_name = file.replace(".csv", "").replace("_", ".")
        df = pd.read_csv(os.path.join(data_folder, file), index_col="Date", parse_dates=True)
        data[stock_name] = df.squeeze()

data = pd.DataFrame(data)
returns = data.pct_change().dropna()

colors = sns.color_palette("bright", len(data.columns))

os.makedirs("images", exist_ok=True)
risk = returns.std()

fig = plt.figure(figsize=(16, 12))
fig.patch.set_facecolor("#1e1e2e")
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.3)

# 1. Stock Price Comparison
ax1 = fig.add_subplot(gs[0, :])
for i, col in enumerate(data.columns):
    ax1.plot(data.index, data[col], label=col, color=colors[i], linewidth=1.5)
ax1.set_title("Stock Price Comparison (2019–2024)", fontsize=14, pad=10)
ax1.set_xlabel("Date")
ax1.set_ylabel("Price (INR)")
ax1.legend(loc="upper left", framealpha=0.3)

# 2. Daily Returns
ax2 = fig.add_subplot(gs[1, 0])
for i, col in enumerate(returns.columns):
    ax2.plot(returns.index, returns[col], label=col, color=colors[i], linewidth=0.8, alpha=0.8)
ax2.set_title("Daily Returns", fontsize=13)
ax2.set_xlabel("Date")
ax2.set_ylabel("Return")
ax2.legend(loc="upper left", fontsize=7, framealpha=0.3)

# 3. Correlation Heatmap
ax3 = fig.add_subplot(gs[1, 1])
corr = returns.corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax3,
            linewidths=0.5, cbar_kws={"shrink": 0.8})
ax3.set_title("Return Correlation Heatmap", fontsize=13)
ax3.tick_params(axis='x', rotation=30)
ax3.tick_params(axis='y', rotation=0)

plt.suptitle("Stock Market Analysis Dashboard", fontsize=16, y=1.01, color="white")
plt.savefig("images/dashboard.png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
plt.show()

# Correlation Heatmap - separate image
corr = returns.corr()
fig_corr, ax_corr = plt.subplots(figsize=(8, 6))
fig_corr.patch.set_facecolor("#1e1e2e")
ax_corr.set_facecolor("#1e1e2e")
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax_corr,
            linewidths=0.5, cbar_kws={"shrink": 0.8})
ax_corr.set_title("Stock Correlation", fontsize=14, color="white")
ax_corr.tick_params(colors="white")
plt.tight_layout()
plt.savefig("images/correlation_heatmap.png", dpi=150, bbox_inches="tight", facecolor=fig_corr.get_facecolor())
plt.show()

# Risk & Average Returns - combined image
avg_return = returns.mean()
fig2, (ax_left, ax_right) = plt.subplots(1, 2, figsize=(16, 6))
fig2.patch.set_facecolor("#1e1e2e")

for ax in (ax_left, ax_right):
    ax.set_facecolor("#1e1e2e")
    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")

# Average Returns
bars1 = ax_left.bar(avg_return.index, avg_return.values, color=colors[:len(avg_return)], edgecolor="white", linewidth=0.5)
ax_left.set_title("Average Daily Returns", fontsize=13, color="white")
ax_left.set_xlabel("Stock")
ax_left.set_ylabel("Average Return")
ax_left.axhline(0, color="white", linewidth=0.8, linestyle="--", alpha=0.5)
for bar, val in zip(bars1, avg_return.values):
    ax_left.text(bar.get_x() + bar.get_width() / 2,
                 bar.get_height() + (0.00002 if val >= 0 else -0.00008),
                 f"{val:.5f}", ha="center", va="bottom", fontsize=10, color="white")

# Risk
bars2 = ax_right.bar(risk.index, risk.values, color=colors[:len(risk)], edgecolor="white", linewidth=0.5)
ax_right.set_title("Risk (Std Dev of Daily Returns)", fontsize=13, color="white")
ax_right.set_xlabel("Stock")
ax_right.set_ylabel("Standard Deviation")
for bar, val in zip(bars2, risk.values):
    ax_right.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.0005,
                  f"{val:.4f}", ha="center", va="bottom", fontsize=10, color="white")

fig2.suptitle("Risk & Average Returns Analysis", fontsize=15, color="white")
plt.tight_layout()
plt.savefig("images/risk_avg_returns.png", dpi=150, bbox_inches="tight", facecolor=fig2.get_facecolor())
plt.show()

# Reliance Moving Averages + Avg Returns - combined image
import yfinance as yf
reliance_raw = yf.download("RELIANCE.NS", start="2019-01-01", end="2024-01-01")
price_col = 'Close' if 'Close' in reliance_raw.columns else 'Adj Close'
reliance = reliance_raw[[price_col]].copy()
reliance.columns = ["Price"]
reliance['MA50'] = reliance['Price'].rolling(50).mean()
reliance['MA200'] = reliance['Price'].rolling(200).mean()

fig3, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(14, 10))
fig3.patch.set_facecolor("#1e1e2e")

for ax in (ax_top, ax_bot):
    ax.set_facecolor("#1e1e2e")
    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")

# Moving Averages
ax_top.plot(reliance.index, reliance['Price'], label="Price", color="#00cfff", linewidth=1.2)
ax_top.plot(reliance.index, reliance['MA50'], label="MA50", color="#f9c74f", linewidth=1.2)
ax_top.plot(reliance.index, reliance['MA200'], label="MA200", color="#f94144", linewidth=1.2)
ax_top.set_title("Reliance Moving Averages", fontsize=13, color="white")
ax_top.set_xlabel("Date")
ax_top.set_ylabel("Price (INR)")
ax_top.legend(framealpha=0.3)

# Average Returns
avg_return = returns.mean()
bars = ax_bot.bar(avg_return.index, avg_return.values, color=colors[:len(avg_return)], edgecolor="white", linewidth=0.5)
ax_bot.set_title("Average Daily Returns per Stock", fontsize=13, color="white")
ax_bot.set_xlabel("Stock")
ax_bot.set_ylabel("Average Return")
ax_bot.axhline(0, color="white", linewidth=0.8, linestyle="--", alpha=0.5)
for bar, val in zip(bars, avg_return.values):
    ax_bot.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + (0.00002 if val >= 0 else -0.00008),
                f"{val:.5f}", ha="center", va="bottom", fontsize=10, color="white")

fig3.suptitle("Reliance MA & Average Returns", fontsize=15, color="white")
plt.tight_layout()
plt.savefig("images/ma_avg_returns.png", dpi=150, bbox_inches="tight", facecolor=fig3.get_facecolor())
plt.show()

# Portfolio Summary - separate image
weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2])
avg_return = returns.mean()
portfolio_return = np.sum(avg_return * weights)
portfolio_risk = np.sqrt(np.dot(weights.T, np.dot(returns.cov(), weights)))

fig_p, ax_p = plt.subplots(figsize=(8, 5))
fig_p.patch.set_facecolor("#1e1e2e")
ax_p.set_facecolor("#1e1e2e")
ax_p.axis("off")

metrics = [("Portfolio Return (Daily)", f"{portfolio_return:.6f}"),
           ("Portfolio Risk (Std Dev)", f"{portfolio_risk:.6f}"),
           ("Weights", "20% each (Equal)"),
           ("Stocks", ", ".join(data.columns))]

y = 0.85
for label, value in metrics:
    ax_p.text(0.1, y, label, fontsize=13, color="#a0a0c0", va="center")
    ax_p.text(0.65, y, value, fontsize=13, color="white", va="center", fontweight="bold")
    y -= 0.18

ax_p.set_title("Portfolio Summary", fontsize=16, color="white", pad=15)
plt.tight_layout()
plt.savefig("images/portfolio_summary.png", dpi=150, bbox_inches="tight", facecolor=fig_p.get_facecolor())
plt.show()
