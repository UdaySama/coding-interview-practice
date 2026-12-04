arr = [0, 1, 0, 3, 12]
result = []
count = 0
for num in arr:
    if num == 0:
        count+=1
    else:
        result.append(num)

for i in range(count):
    result.append(0)

print(result)