s = "i Love you sid"
count, in_Word = 0, False

for ch in s:
    if ch != " " and not in_Word:
        count += 1
        in_Word = True
    elif ch == " ":
        in_Word = False

print(count)