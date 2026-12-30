prices = [100, 110, 99, 105, 120]
total_multiplier = 1
for i in range(1,len(prices)):
    return_i = (prices[i] - prices[i-1])/prices[i-1]
    print(f"Return from day {i} to day {i+1} is {return_i*100:.2f}%")
    total_multiplier = total_multiplier * (1+return_i)
    