nums = [40, 1, 100, 25, 10]

def sort_list(arr):
    res = list(arr)
    n = len(res)
    for i in range(n - 1):
        for j in range(n - 1- i):
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
    return res
    

print(sort_list(nums))