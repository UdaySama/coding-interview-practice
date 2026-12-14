a, b = 0, 1
n = 5
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
