s = 'hello world'
c = 0

for char in s:
    if char in 'aeiouAEIOU':
        c += 1

print(c)