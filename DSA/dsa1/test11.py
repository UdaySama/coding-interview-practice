s = 'I luv sid'
w = s.split()
r =[]
for i in range(len(w) -1, -1, -1):
    r.append(w[i])

print(" ".join(r))