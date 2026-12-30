import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def total_return(returns):
    """Turn daily returns into one total return, e.g. 0.65 = +65%."""
    return (1 + returns).prod() - 1
def sharpe_ratio(returns):
    """Return per unit of wobble, scaled to a year."""
    return returns.mean() / returns.std() * (252 ** 0.5)

spy_close = pd.read_parquet("data/raw/SPY.parquet")["Close"]
qqq_close = pd.read_parquet("data/raw/QQQ.parquet")["Close"]


ratio = spy_close / qqq_close
ratio = ratio.loc["2015-01-01":"2021-12-31"]
mean_ratio = ratio.rolling(60).mean()
std_ratio = ratio.rolling(60).std()
z=(ratio - mean_ratio) / (std_ratio)


z_clean = z.dropna()                                   # remove the first 59 NaN days (rolling warm-up)

pct_below = (z_clean < -2).mean() * 100                # fraction of True days → %
pct_above = (z_clean > 2).mean() * 100

print(f"Days with z below -2: {pct_below:.1f}%")
print(f"Days with z above +2: {pct_above:.1f}%")
print(f"Total beyond ±2:      {pct_below + pct_above:.1f}%  (normal distribution: ~4.6%)")

spy_returns = spy_close.pct_change().loc["2015-01-01":"2021-12-31"]
qqq_returns = qqq_close.pct_change().loc["2015-01-01":"2021-12-31"]
gap_move = spy_returns - qqq_returns
position = (z < -2) * 1 - (z > 2) * 1
strategy_returns = position.shift(1) * gap_move

print(f"Total return: {total_return(strategy_returns)*100:.2f}%")
print(f"Sharpe ratio {sharpe_ratio(strategy_returns):.2f}")   

plt.figure(figsize=(12, 6))
plt.plot(ratio, label="SPY / QQQ ratio")           # the ratio itself, every day
plt.plot(mean_ratio, label="60-day mean of ratio") # its rolling average
plt.title("SPY/QQQ ratio v 60 day mean ratio")
plt.legend()
plt.show()


plt.figure(figsize=(12, 6))
plt.plot(z, label="Z-score")                                # how many SDs from the mean
plt.axhline(2, color="red", linestyle="--", label="+2 SD")  # "too high" line
plt.axhline(-2, color="red", linestyle="--", label="-2 SD") # "too low" line
plt.axhline(0, color="gray")                                # the mean (z = 0)
plt.title("Z-score of SPY/QQQ ratio, TRAIN period (2015–2021)")
plt.legend()
plt.show()

