import yfinance as yf
df = yf.download("SPY", start="2015-01-01", multi_level_index=False)
close = df["Close"]
ma50 = close.rolling (50).mean()

signal = close > ma50
print(signal.tail(10))

in_days = signal.sum()
total_days = len(signal)
pct_in = in_days / total_days * 100


print(f"Number of days price is above 50-day MA: {signal.sum()}")
print(f"Percent of time we are in the market is {pct_in:.2f}%")

daily_returns = close.pct_change()

shifted_signal = signal.shift(1, fill_value=False)   # yesterday's decision, gap = "not in"
strategy_returns = daily_returns * shifted_signal    # in: SPY's return, out: 0

check = df[[]].assign(signal=signal, shifted=shifted_signal,
                      ret=daily_returns, strat=strategy_returns)
print(check.iloc[50:60])

growth = (1 + strategy_returns).prod()
total_return = growth - 1
print(f"Total strategy return: {total_return*100:.2f}%")

bh_growth = (1 + daily_returns).prod()      # bh = buy and hold
bh_total_return = bh_growth - 1
print(f"Buy and hold return: {bh_total_return*100:.2f}%")

how_many_days = len(strategy_returns)
print(f"Number of days in the strategy: {how_many_days}")

how_many_days_in = shifted_signal.sum()
print(f"Number of days in the strategy: {how_many_days_in}")