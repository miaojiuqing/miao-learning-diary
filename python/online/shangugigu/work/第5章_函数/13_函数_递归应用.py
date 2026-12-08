def dg(n):
    if n == 0:
        return 1
    else:
        return n * dg(n - 1)
    
n = 5
print(f"{n}的阶乘为{dg(5)}")