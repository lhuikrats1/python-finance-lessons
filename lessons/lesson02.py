prices = [100, 110, 99, 105, 120]
print(f"firstprice is {prices[0]}")
print(f"lastprice is {prices[-1]}")
total_return = (prices[-1] - prices[0])/prices[0]
print(f"Total return is {total_return*100:.2f}%")
return_2_3 = (prices[2] - prices[1])/prices[1]
print(f"Return from day 2 to day 3 is {return_2_3*100:.2f}%")