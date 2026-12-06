
stack = []
min_stack = []

n = int(input())

for i in range(n):
    value = int(input())
    stack.append(value)

    if len(min_stack) == 0 or value <= min_stack[-1]:
        min_stack.append(value)

print("Stack:", stack)
print("Minimum:", min_stack[-1] if min_stack else "Empty")

if stack:
    popped = stack.pop()

    if min_stack and popped == min_stack[-1]:
        min_stack.pop()

print("After Pop:", stack)

if min_stack:
    print("Minimum:", min_stack[-1])
else:
    print("Stack is Empty")
