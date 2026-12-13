def removeDuplicates(arr):
    seen = set()
    res = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            res.append(item)
    return res

print(removeDuplicates([1, 2, 2, 3, 4, 4, 5]))