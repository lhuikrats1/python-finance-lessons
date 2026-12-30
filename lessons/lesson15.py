import numpy as np

lucky_people = 0 
rng = np.random.default_rng(123)   
for person in range (1000):   
    flips = rng.integers(0, 2, size=100) 
    heads = (flips == 1).sum()  
    if heads >= 60:
        lucky_people += 1
print(f"Number of lucky people: {lucky_people}")  