arr = [1, 2, 3, 4, 5, 6]
e= list(filter(lambda x : x % 2 == 0, arr))
o = list(filter(lambda x : x % 2 !=0, arr))


print(e)
print(o)