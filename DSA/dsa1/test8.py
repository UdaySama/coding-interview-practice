arr = [10, 25, 5, 40, 15]
first = second = float('-inf')

for num in arr:
    if num > first:
        second = first
        first = num
    elif num > second and num != first:
        second = num


print(second)