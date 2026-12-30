import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
from scipy.stats import norm
import math

def bs_call(price, strike, vol):
    """Black-Scholes call price (interest rate = 0). vol = vol over the option's life."""
    d1 = (np.log(price / strike) + 1/2 * vol**2) / vol
    d2 = d1 - vol
    return price * norm.cdf(d1) - strike * norm.cdf(d2)

print(f"{bs_call(500, 530, 0.0462):.2f}")

market_price = 12
low = 0.001
high = 1

for step in range(30):
    middle = (high+low)/2
    if bs_call(500,500, middle) > market_price:
        high = middle
    else: 
        low = middle


implied_vol_21d = middle
print(f"Implied 21-day vol: {implied_vol_21d:.4f}")

yearly_vol = (implied_vol_21d) * (12**0.5)
print(f"Implied yearly vol: {yearly_vol:.4f}")