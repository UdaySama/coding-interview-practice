def add(*args):
    print(args)
    print(type(args))
    return sum(args)


print(add(10, 20, 30))
print(add(1, 2,3 , 4))