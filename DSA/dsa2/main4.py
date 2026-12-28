def validParenthesses(s):
    stack = []
    pairs = {
        ")": "(" , "}" : "{", "]" : "["
    }

    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0

print(validParenthesses("{[()]}"))
print(validParenthesses("([)]"))