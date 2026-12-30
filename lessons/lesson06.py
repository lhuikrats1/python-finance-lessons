import yfinance as yf

df = yf.download("SPY", start="2015-01-01")

print(df.head())     # first 5 rows
print(df.tail())     # last 5 rows
print(df.shape)      # (rows, columns)