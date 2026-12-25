def swapLastFirstNum(arr):
    res = []
    for item in arr:
        res.append(item)

    if len(res) >= 2:
        temp = res[0]
        res[0] = res[len(res) - 1]
        res[len(res) - 1] = temp
        
    return res

print(swapLastFirstNum([1, 2, 3, 4]))