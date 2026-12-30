import yfinance as yf
df = yf.download("SPY", start="2015-01-01", multi_level_index=False)
close = df["Close"]
rets = close.pct_change()
print(rets.head())

def calc_return(old, new):
    ret = (new - old) / old
    return ret  
print(calc_return(close.iloc[0], close.iloc[1]))
print(rets.iloc[1])