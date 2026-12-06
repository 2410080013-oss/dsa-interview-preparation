
stack1 = []
stack2 = []

n = int(input())

for i in range(n):
    value = int(input())
    stack1.append(value)

print("Queue:", stack1[::-1])


if not stack2:
    while stack1:
        stack2.append(stack1.pop())

if stack2:
    removed = stack2.pop()
    print("Removed:", removed)

remaining = stack2[::-1] + stack1[::-1]

print("After Dequeue:", remaining)
