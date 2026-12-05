nested = [[1, 2, 3], [4, 5], [6], [7, 8, 9]]
flat = []
for subItem in nested:
    for item in subItem:
        flat.append(item)


print(flat)