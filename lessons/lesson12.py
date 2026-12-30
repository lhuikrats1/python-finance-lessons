import yfinance as yf

COST_PER_SWITCH = 0.002   # 0.2% per trade (fee + slippage)
WINNERS = {"SPY": 200, "QQQ": 150, "IWM": 200}   # best MA per ticker, picked on TRAIN (2015-2021)
DATA_START = "2015-01-01"                         # download from here (MA warm-up)
TEST_START = "2022-01-01"                         # count results only from here (out-of-sample)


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
    """Moving-average strategy vs buy and hold, results on the TEST period only."""
    # 1. Get the data (from 2015, so the MA is warmed up by 2022)
    df = yf.download(ticker, start=DATA_START,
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

    # 5. Keep only the TEST period (warm-up data is thrown away here)
    daily_returns = daily_returns.loc[TEST_START:]
    net_returns = net_returns.loc[TEST_START:]
    switches = switches.loc[TEST_START:]

    # 6. Results
    print(f"\n===== {ticker} MA{ma_length} (TEST {TEST_START} onwards) =====")
    print(f"Switches:                 {switches.sum()}")
    print(f"Buy and hold return:      {total_return(daily_returns)*100:.2f}%")
    print(f"Strategy return (costs):  {total_return(net_returns)*100:.2f}%")
    print(f"Buy and hold max DD:      {max_drawdown(daily_returns)*100:.2f}%")
    print(f"Strategy max DD (costs):  {max_drawdown(net_returns)*100:.2f}%")
    print(f"Buy and hold Sharpe:      {sharpe_ratio(daily_returns):.2f}")
    print(f"Strategy Sharpe (costs):  {sharpe_ratio(net_returns):.2f}")


for ticker, ma_length in WINNERS.items():   # ("SPY", 200), ("QQQ", 150), ("IWM", 200)
    run_backtest(ticker, ma_length)
