import numpy as np
import pandas as pd

# ---------- ONCE: real data and strategy ----------
close = pd.read_parquet("data/raw/SPY.parquet")["Close"]

moving_average = close.rolling(200).mean()
signal = close > moving_average
shifted_signal = signal.shift(1, fill_value=False)    # trade on yesterday's signal
daily_returns = close.pct_change()
switches = signal != shifted_signal
net_returns = daily_returns * shifted_signal - switches * 0.002
test_returns = net_returns.loc["2022-01-01":].to_numpy()   # the "bag of balls"


def sharpe_ratio(returns):
    return returns.mean() / returns.std() * (252 ** 0.5)


print(f"Real test Sharpe: {sharpe_ratio(test_returns):.2f}")

rng = np.random.default_rng(42)     # ONE generator, before the loop
worse_than_bh = 0                   # counter starts at 0, before the loop

# ---------- 10,000 TIMES: fake histories ----------
for i in range(10000):
    fake = rng.choice(test_returns, size=len(test_returns), replace=True)   # pull days, put them back
    if sharpe_ratio(fake) < 0.66:                                           # worse than buy and hold?
        worse_than_bh += 1

# ---------- ONCE: result ----------
print(f"Fake histories with Sharpe < 0.66: {worse_than_bh / 10000 * 100:.1f}%")