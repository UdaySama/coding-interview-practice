nums = [40, 1, 100, 25, 10]

def minNum(a):
    minimum = a[0] 
    for val in a[1:]:
        if val < minimum:
            minimum = val
    return minimum

    

print(minNum(nums))