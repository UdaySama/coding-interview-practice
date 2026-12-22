nums = [40, 1, 100, 25, 10]

def maxNum(a):
    maximum = a[0] 
    for val in a[1:]:
        if val > maximum:
            maximum = val
    return maximum

    

print(maxNum(nums))