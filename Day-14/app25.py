def moveZeros(arr):
    return [n for n in arr if n != 0] + [n for n in arr if n == 0]

print(moveZeros([0, 1, 0, 3, 12]))