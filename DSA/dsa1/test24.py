arr = [1, 2, 3, 4, 5, 6]
e= []
o = []
for num in arr:
    if num % 2 == 0:
        e.append(num)
    else:
        o.append(num)


print(e)
print(o)