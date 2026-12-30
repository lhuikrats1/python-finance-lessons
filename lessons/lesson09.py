import yfinance as yf
import matplotlib.pyplot as plt


# 1. Get the data
df = yf.download("SPY", start="2015-01-01", multi_level_index=False)
close = df["Close"]

# 2. The signal: are we above the 50-day MA?
ma50 = close.rolling(50).mean()
signal = close > ma50
shifted_signal = signal.shift(1, fill_value=False)   # trade on yesterday's signal (no look-ahead)

# 3. Returns
daily_returns = close.pct_change()
strategy_returns = daily_returns * shifted_signal    # in: SPY's return, out: 0

# ---- YOUR CODE BELOW ----
# equity =
# peak =
# drawdown =
# print max drawdown



# STRATEGY
equity = (1 + strategy_returns).cumprod()      # account value every day
peak = equity.cummax()                         # highest value so far
drawdown = (equity - peak) / peak              # drop from peak, every day
worst_drop = drawdown.min()                    # worst drop ever
print(f"Strategy max drawdown: {worst_drop*100:.2f}%")

# BUY AND HOLD: same 5 lines, input swapped, bh_ added
bh_equity = (1 + daily_returns).cumprod()
bh_peak = bh_equity.cummax()
bh_drawdown = (bh_equity - bh_peak) / bh_peak
bh_worst_drop = bh_drawdown.min()
print(f"Buy and hold max drawdown: {bh_worst_drop*100:.2f}%")

# TRANSACTION COSTS
cost_per_switch = 0.001                            # 0.1% per trade (fee + slippage)
switches = signal != shifted_signal                # True on days we buy or sell
costs = switches * cost_per_switch                 # True*0.001 = 0.001, False*0.001 = 0
net_returns = strategy_returns - costs             # take the cost away on switch days only
net_equity = (1 + net_returns).cumprod()           # account value after costs
print(f"Strategy return after costs: {(net_equity.iloc[-1] - 1)*100:.2f}%")

plt.plot(bh_equity, label="Buy and hold equity")
plt.plot(equity, label="Strategy equity")
plt.legend()
plt.show()

plt.plot(drawdown, label="Strategy drawdown")
plt.plot(bh_drawdown, label="Buy and hold drawdown")
plt.legend()
plt.show()