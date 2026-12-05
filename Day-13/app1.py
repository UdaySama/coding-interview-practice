nested = [[1, 2, 3], [4, 5], [6], [7, 8, 9]]
flat = []

for subitem in nested:
    for item in subitem:
        flat.append(item)

print(flat)