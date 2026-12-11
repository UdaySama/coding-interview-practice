nums = [1, 2, 3, 2, 4, 1, 5, 3]
uni = []

for num in nums:
    if num not in uni:
        uni.append(num)


print(uni)