def moveZeros(arr):
    res =list(arr)
    writeIdx = 0
    for val in res:
        if val != 0:
            res[writeIdx] = val
            writeIdx += 1
    while writeIdx < len(res):
        res[writeIdx] = 0
        writeIdx += 1
    return res

print(moveZeros([0, 1, 0, 3, 12]))
