
s = input()

stack = []

for char in s:
    if char == '(' or char == '{' or char == '[':
        stack.append(char)

    else:
        if len(stack) == 0:
            print("Not Balanced")
            break

        top = stack.pop()

        if char == ')' and top != '(':
            print("Not Balanced")
            break

        if char == '}' and top != '{':
            print("Not Balanced")
            break

        if char == ']' and top != '[':
            print("Not Balanced")
            break

else:
    if len(stack) == 0:
        print("Balanced")
    else:
        print("Not Balanced")
