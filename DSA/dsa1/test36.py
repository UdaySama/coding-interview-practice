from itertools import accumulate

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

prefix = list(accumulate(arr))
minimum = 0
maximum = float('-inf')

for total in prefix:
    maximum = max(maximum, total - minimum)
    minimum = min(minimum, total)


print(maximum)



