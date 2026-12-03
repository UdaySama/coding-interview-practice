s = 'madam'

left = 0
right = len(s)-1

is_Palindrom = True

while left < right:
    if s[left] != s[right]:
        is_Palindrom = False
        break
    left+=1
    right-=1

print(is_Palindrom)