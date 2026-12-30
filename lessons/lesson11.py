import yfinance as yf

COST_PER_SWITCH = 0.002   # 0.2% per trade (fee + slippage)
TICKERS = ["SPY", "QQQ", "IWM"]
MA_LENGTHS = [10, 20, 50, 100, 150, 200]   # max 200: train data is only ~1,760 days
TRAIN_START = "2015-01-01"
TRAIN_END = "2022-01-01"                   # 2022+ is the TEST data: don't touch yet!


def total_return(returns):
    """Turn daily returns into one total return, e.g. 0.65 = +65%."""
    return (1 + returns).prod() - 1


def max_drawdown(returns):
    """Worst drop from a peak, e.g. -0.20 = -20%."""
    equity = (1 + returns).cumprod()      # account value every day
    peak = equity.cummax()                # highest value so far
    drawdown = (equity - peak) / peak     # drop from peak, every day
    return drawdown.min()                 # the worst one


def sharpe_ratio(returns):
    """Return per unit of wobble, scaled to a year."""
    return returns.mean() / returns.std() * (252 ** 0.5)


def run_backtest(ticker, ma_length):
    """Moving-average strategy vs buy and hold for one ticker and one MA length."""
    # 1. Get the data (TRAIN period only)
    df = yf.download(ticker, start=TRAIN_START, end=TRAIN_END,
                     multi_level_index=False, progress=False)
    close = df["Close"]

    # 2. The signal: are we above the moving average? Trade on yesterday's signal.
    moving_average = close.rolling(ma_length).mean()   # ma_length = number, moving_average = line
    signal = close > moving_average
    shifted_signal = signal.shift(1, fill_value=False)

    # 3. Returns
    daily_returns = close.pct_change()                   # buy and hold
    strategy_returns = daily_returns * shifted_signal    # in: return, out: 0

    # 4. Transaction costs: pay only on switch days
    switches = signal != shifted_signal
    net_returns = strategy_returns - switches * COST_PER_SWITCH

    # 5. Results
    print(f"\n===== {ticker} MA{ma_length} =====")
    print(f"Switches:                 {switches.sum()}")
    print(f"Buy and hold return:      {total_return(daily_returns)*100:.2f}%")
    print(f"Strategy return (costs):  {total_return(net_returns)*100:.2f}%")
    print(f"Buy and hold max DD:      {max_drawdown(daily_returns)*100:.2f}%")
    print(f"Strategy max DD (costs):  {max_drawdown(net_returns)*100:.2f}%")
    print(f"Buy and hold Sharpe:      {sharpe_ratio(daily_returns):.2f}")
    print(f"Strategy Sharpe (costs):  {sharpe_ratio(net_returns):.2f}")


for ticker in TICKERS:
    for ma_length in MA_LENGTHS:
        run_backtest(ticker, ma_length)
