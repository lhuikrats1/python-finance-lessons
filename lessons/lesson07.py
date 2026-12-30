import yfinance as yf
def calc_return(old, new):
    ret = (new - old) / old
    return ret  
df = yf.download("SPY", start="2015-01-01", multi_level_index=False)
close = df["Close"]
ma50 = close.rolling(50).mean()
ma200 = close.rolling(200).mean()
ma20 = close.rolling(20).mean()
price = close.iloc[-1]
ma = ma50.iloc[-1]
print(f"Price: {close.iloc[-1]:.2f}")
print(f"50-day MA: {ma50.iloc[-1]:.2f}")

print(f"price is above 50-day MA: {close.iloc[-1] > ma50.iloc[-1]}")
print(f"price is below 50-day MA: {close.iloc[-1] < ma50.iloc[-1]}")

if ma > price:
    print("Price is in a downtrend")
else:
    print("Price is in an uptrend")



diff = calc_return(ma50.iloc[-1], close.iloc[-1])
print(f"Price is {diff*100:.2f}% from the MA50")


import matplotlib.pyplot as plt

plt.plot(close, label="SPY price")
plt.plot(ma50, label="50-day MA")
plt.plot(ma20, label="20-day MA")
plt.plot(ma200, label="200-day MA")
plt.legend()
plt.show()