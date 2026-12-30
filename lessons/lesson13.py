import yfinance as yf
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# ---------------- SETTINGS ----------------
COST_PER_SWITCH = 0.002                    # 0.2% per trade (fee + slippage)
TICKERS = ["SPY", "QQQ", "IWM", "DIA"]
MA_LENGTHS = [10, 20, 50, 100, 150, 200]
DATA_START = "2015-01-01"
TRAIN_END = "2021-12-31"                   # pick the best MA using data up to here
TEST_START = "2022-01-01"                  # then test it ONCE from here on


# ---------------- DATA ----------------
def load_prices(ticker, refresh=False):
    """Load prices from data/raw/ if saved, otherwise download and save them."""
    path = Path("data/raw") / f"{ticker}.parquet"
    if path.exists() and not refresh:                  # file exists AND we don't want a refresh
        print(f"Loading {ticker} from file")
        return pd.read_parquet(path)
    print(f"Downloading {ticker}")
    df = yf.download(ticker, start=DATA_START, multi_level_index=False, progress=False)
    path.parent.mkdir(parents=True, exist_ok=True)     # make the folder if missing
    df.to_parquet(path)                                # save for next time
    return df


# ---------------- MEASURING TOOLS ----------------
def total_return(returns):
    """Turn daily returns into one total return, e.g. 0.65 = +65%."""
    return (1 + returns).prod() - 1


def max_drawdown(returns):
    """Worst drop from a peak, e.g. -0.20 = -20%."""
    equity = (1 + returns).cumprod()
    peak = equity.cummax()
    drawdown = (equity - peak) / peak
    return drawdown.min()


def sharpe_ratio(returns):
    """Return per unit of wobble, scaled to a year."""
    return returns.mean() / returns.std() * (252 ** 0.5)


# ---------------- THE STRATEGY ----------------
def strategy_returns(close, ma_length):
    """Daily returns for buy and hold and for the MA strategy (after costs)."""
    moving_average = close.rolling(ma_length).mean()
    signal = close > moving_average
    shifted_signal = signal.shift(1, fill_value=False)    # trade on yesterday's signal

    daily_returns = close.pct_change()                     # buy and hold
    switches = signal != shifted_signal
    net_returns = daily_returns * shifted_signal - switches * COST_PER_SWITCH
    return daily_returns, net_returns, switches


# ---------------- STEP 1: TRAIN ----------------
def pick_best_ma(close):
    """Try every MA length on TRAIN data only. Return the one with the best Sharpe."""
    best_ma = None
    best_sharpe = -999                                     # start very low, so any real Sharpe beats it
    for ma_length in MA_LENGTHS:
        _, net_returns, _ = strategy_returns(close, ma_length)   # _ = "I don't need this one"
        train_sharpe = sharpe_ratio(net_returns.loc[:TRAIN_END])
        if train_sharpe > best_sharpe:                     # new best so far? remember it
            best_sharpe = train_sharpe
            best_ma = ma_length
    return best_ma, best_sharpe


# ---------------- STEP 2: TEST ----------------
def test_ma(ticker, close, ma_length, train_sharpe):
    """Run the chosen MA ONCE on the TEST data and print the results."""
    daily_returns, net_returns, switches = strategy_returns(close, ma_length)
    daily_returns = daily_returns.loc[TEST_START:]
    net_returns = net_returns.loc[TEST_START:]
    switches = switches.loc[TEST_START:]

    print(f"\n===== {ticker}: best MA on train = MA{ma_length} =====")
    print(f"Train Sharpe (strategy):  {train_sharpe:.2f}")
    print(f"Test switches:            {switches.sum()}")
    print(f"Test return  B&H / strat: {total_return(daily_returns)*100:.2f}% / {total_return(net_returns)*100:.2f}%")
    print(f"Test max DD  B&H / strat: {max_drawdown(daily_returns)*100:.2f}% / {max_drawdown(net_returns)*100:.2f}%")
    print(f"Test Sharpe  B&H / strat: {sharpe_ratio(daily_returns):.2f} / {sharpe_ratio(net_returns):.2f}")

    # Chart: test period only
    bh_equity = (1 + daily_returns).cumprod()          # equity comes from RETURNS
    strategy_equity = (1 + net_returns).cumprod()      # net_returns = strategy after costs
    plt.figure(figsize=(12, 6))                        # a new chart for this ticker
    plt.plot(bh_equity, label="Buy and hold")
    plt.plot(strategy_equity, label=f"Strategy MA{ma_length}")
    plt.title(f"{ticker}: TEST period ({TEST_START} onwards)")
    plt.legend()


# ---------------- RUN IT ----------------
for ticker in TICKERS:
    df = load_prices(ticker)                               # from file if saved, else download
    close = df["Close"]
    best_ma, train_sharpe = pick_best_ma(close)            # step 1: train
    test_ma(ticker, close, best_ma, train_sharpe)          # step 2: test

plt.show()                                                 # OUTSIDE the loop: show all 4 charts at once
