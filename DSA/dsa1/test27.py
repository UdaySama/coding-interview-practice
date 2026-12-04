s1 = 'listen'
s2 = 'silent'

if len(s1) != len(s2):
    print(False)
else:
    for char in s1:
        if s1.count(char) != s2.count(char):
            print(False)
            break
    else:
        print(True)