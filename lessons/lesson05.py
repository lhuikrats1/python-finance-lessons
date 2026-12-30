prices = [200, 210, 205, 190, 195, 220, 215, 230]

def calc_return(old, new):
    return (new - old) / old

def to_percent(x):
    return f"{x*100:.2f}%"
up_days = 0
down_days = 0
best_ret = calc_return(prices[0], prices[1])   # the first real return
best_day = 1                                   # it happened on day 1→2

for i in range(1, len(prices)):
    ret = calc_return(prices[i-1], prices[i])
    print(f"Day {i} to {i+1}: {to_percent(ret)}")
    if ret > 0:
            print ("Up Day")
            up_days += 1
    else:
            print ("Down Day")
            down_days += 1
    if ret > best_ret:
        best_ret = ret
        best_day = i
        

print(f"Up days: {up_days}")
print(f"Down days: {down_days}")
print(f"Best return was {best_ret*100:.2f}% from day {best_day} to day {best_day+1}")