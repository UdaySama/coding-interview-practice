from collections import Counter

s = 'aabbcde'

frq =Counter(s)

for char in s:
    if frq[char] == 1:
        print(char)
        break