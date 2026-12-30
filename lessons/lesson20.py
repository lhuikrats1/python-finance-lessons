import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
from scipy.stats import norm

price = 500
strikes = np.arange(450, 565, 5) 
vols = np.arange(0.02, 0.13, 0.01)     
strike_grid, vol_grid = np.meshgrid(strikes, vols)

d1= (np.log(price/strike_grid) + 1/2 * vol_grid**2) / vol_grid
d2 = d1 - vol_grid
call_price = (price * norm.cdf(d1)) - (strike_grid * norm.cdf(d2))

strike_grid, vol_grid = np.meshgrid(strikes, vols)   
fig = plt.figure(figsize=(12,8))
ax = fig.add_subplot(projection = "3d")
ax.plot_surface(strike_grid, vol_grid, call_price, cmap="viridis")
ax.set_xlabel("Strike")
ax.set_ylabel("21-day vol")
ax.set_zlabel("Call price ($)")
plt.show()