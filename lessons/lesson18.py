import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

spy_close = pd.read_parquet("data/raw/SPY.parquet")["Close"]


daily_returns = spy_close.pct_change()

# STEP 2: daily volatility for each year
daily_vol_per_year = daily_returns.groupby(daily_returns.index.year).std()


annual_vol_per_year = daily_vol_per_year * (252 ** 0.5) 

print(annual_vol_per_year * 100)

monthly_vol = daily_returns.rolling(21).std()*(252 ** 0.5)
realized_next_month = monthly_vol.shift(-21)
print(monthly_vol)

plt.plot(realized_next_month, label = "Volatility that happened")
plt.figure(figsize=(12, 6))
plt.plot(monthly_vol, label = "monthly_volatily")
plt.title("Monthly volatility")
plt.axhline(monthly_vol.mean(), color="red", linestyle="--", label="Average vol")
plt.legend()
plt.show()