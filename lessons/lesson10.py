import yfinance as yf

COST_PER_SWITCH = 0.002   # 0.2% per trade (fee + slippage)
TICKERS = ["SPY", "QQQ", "IWM"]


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
    return returns.mean() / returns.std() * (252 ** 0.5)


def run_backtest(ticker):
    """MA50 strategy vs buy and hold for one ticker. Prints the results."""
    # 1. Get the data
    df = yf.download(ticker, start="2015-01-01", multi_level_index=False, progress=False)
    close = df["Close"]

    # 2. The signal: are we above the 50-day MA? Trade on yesterday's signal.
    ma50 = close.rolling(50).mean()
    signal = close > ma50
    shifted_signal = signal.shift(1, fill_value=False)

    # 3. Returns
    daily_returns = close.pct_change()                   # buy and hold
    strategy_returns = daily_returns * shifted_signal    # in: return, out: 0

    # 4. Transaction costs: pay only on switch days
    switches = signal != shifted_signal
    net_returns = strategy_returns - switches * COST_PER_SWITCH

    

    # 5. Results
    print(f"\n===== {ticker} =====")
    print(f"Switches:                 {switches.sum()}")
    print(f"Buy and hold return:      {total_return(daily_returns)*100:.2f}%")
    print(f"Strategy return (costs):  {total_return(net_returns)*100:.2f}%")
    print(f"Buy and hold max DD:      {max_drawdown(daily_returns)*100:.2f}%")
    print(f"Strategy max DD (costs):  {max_drawdown(net_returns)*100:.2f}%")
    print(f"Buy and hold Sharpe:      {sharpe_ratio(daily_returns):.2f}")
    print(f"Strategy Sharpe (costs):  {sharpe_ratio(net_returns):.2f}")


for ticker in TICKERS:
    run_backtest(ticker)
