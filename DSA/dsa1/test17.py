s = "Python is a programming language"
w = s.split()
l = ""

for w in w:
    if len(w) > len(l):
        l = w

print(l)
