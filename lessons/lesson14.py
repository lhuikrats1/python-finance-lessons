import yfinance as yf
import pandas as pd
from pathlib import Path

def load_prices(ticker, refresh=False):
    path = Path("data/raw") / f"{ticker}.parquet"
    if path.exists() and not refresh:                        # file exists AND we don't want a refresh
        print(f"Loading {ticker} from file")
        return pd.read_parquet(path)                  # read the parquet file
    print(f"Downloading {ticker}")
    df = yf.download(ticker, start="2015-01-01", multi_level_index=False, progress=False)
    path.parent.mkdir(parents=True, exist_ok=True)                          # make the folder
    df.to_parquet(path)                             # save df to the file
    return df

prices = load_prices("SPY")
print(prices.tail())