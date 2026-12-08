def wecome(n):
    if n > 1:
        wecome(n - 1)
    print(f'欢迎来到尚硅谷{n}')
wecome(5)