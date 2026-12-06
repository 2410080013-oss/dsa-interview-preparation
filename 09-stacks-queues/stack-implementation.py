
stack = []

n = int(input())

for i in range(n):
    value = int(input())
    stack.append(value)

print("Stack:", stack)


value = int(input())
stack.append(value)

print("After Push:", stack)


if len(stack) > 0:
    stack.pop()

print("After Pop:", stack)

if len(stack) > 0:
    print("Top Element:", stack[-1])
else:
    print("Stack is Empty")
