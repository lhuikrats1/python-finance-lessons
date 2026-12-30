import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

price = 500
strike = 530
vol_21d = 0.0924

rng = np.random.default_rng(42)   

returns_21d = rng.normal(0, vol_21d, size=10000)      
prices_at_expiry = (returns_21d + 1) * (price)                
payoffs = np.maximum(prices_at_expiry - strike, 0)                       
fair_price = payoffs.mean()          
print(f"Fair price: ${fair_price:.2f}")
print(f"Chance the call pays: {(payoffs > 0).mean()*100:.1f}%")

plt.figure(figsize=(12, 6))
plt.hist(prices_at_expiry, bins=100, label="Possible prices at expiry")
plt.axvline(strike, color="red", linestyle="--", label="Strike price")
plt.title(f"10,000 simulated SPY prices in 21 days (vol_21d = {vol_21d})")
plt.xlabel("SPY price at expiry")
plt.ylabel("Number of futures")
plt.legend()
plt.show()