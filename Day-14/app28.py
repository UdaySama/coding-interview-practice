nums = [40, 1, 100, 25, 10]

def maxNum(arr):
    maximum = arr[0]
    for val in arr[1:]:
        if val > maximum:
            maximum = val
    return maximum 
    

print(maxNum(nums))