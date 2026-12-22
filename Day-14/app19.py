a = "listen"
b = 'silent'


def freq(s):
    d = {}
    for ch in s:
        d[ch] = d[ch] + 1 if ch in d else 1 
    return d


print(freq(a) == freq(b))