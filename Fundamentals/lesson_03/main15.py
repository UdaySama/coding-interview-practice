from functools import reduce

numbers = [64, 34, 25, 12, 22, 11, 90]

print(list(map(lambda x : x * 2 , numbers)))
print(list(filter(lambda x : x % 2 == 0, numbers)))
print(reduce(lambda x , y : x + y, numbers))

