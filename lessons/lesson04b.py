def calc_return(old, new):
    return (new - old) / old

def to_percent(x):
    return f"{x*100:.2f}%"

prices = [17, 37, 26, 13, 300]

for i in range(1, len(prices)):
    ret = calc_return(prices[i-1], prices[i])
    print(f"Day {i} to {i+1}: {to_percent(ret)}")