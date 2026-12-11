nums = [12, 45, 2, 41, 31]
first = second = float('-inf')
for num in nums:
    if num > first:
        second = first
        first= num
    elif num > second and num != first:
        second = num
        

print(second)