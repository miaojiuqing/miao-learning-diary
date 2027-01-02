for line in open(0):
    if not line.strip():
        continue
    a, b = map(int, line.split())
    print(a + b)
