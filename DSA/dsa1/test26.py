s = "hello world"

c = sum(1 for char in s if char.lower() in 'aeiou')
print(c)