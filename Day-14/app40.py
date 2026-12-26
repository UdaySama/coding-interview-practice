def secondLargestNumber(arr):
    first = None
    second = None
    for val in arr:
        if first is None or val > first:
            second = first
            first = val
        elif val != first and (second is None or val > second):
            second = val
    return second

print(secondLargestNumber([10, 5, 20, 20, 8]))