
s = input()

stack = []

for char in s:
    stack.append(char)

reversed_string = ""

while stack:
    reversed_string += stack.pop()

print(reversed_string)
