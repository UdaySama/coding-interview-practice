s = 'hello'

arr =list(s)

l = 0
r = len(arr) - 1

v = 'aeiouAEIOU'

while l < r:
    if arr[l] not in v:
        l += 1
    elif arr[r] not in v:
        r -= 1
    else:
        arr[l], arr[r] = arr[r], arr[l]
        l+=1
        r-=1


print("".join(arr))