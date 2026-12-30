def calc_return(old, new):
    ret = (new - old) / old
    return ret

print(calc_return(100, 110))   # 0.1
print(calc_return(110, 99))    # -0.1

def to_percent(x):
    return(f"{x*100:.2f}%")

answer = (calc_return(100, 110))
text = to_percent(answer)
print(f"Return is {text}")