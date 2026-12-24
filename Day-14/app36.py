def secondLargestNumber(arr):
    unique = sorted(set(arr), reverse=True)
    return unique[1] if len(unique) >= 2 else None

print(secondLargestNumber([10, 5, 20, 20, 8]))