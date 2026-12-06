
from collections import deque

queue1 = deque()
queue2 = deque()

n = int(input())

for i in range(n):
    value = int(input())

    queue2.append(value)

    while queue1:
        queue2.append(queue1.popleft())

    queue1, queue2 = queue2, queue1

print("Stack:", list(queue1))

if queue1:
    removed = queue1.popleft()
    print("Removed:", removed)

print("After Pop:", list(queue1))

if queue1:
    print("Top Element:", queue1[0])
else:
    print("Stack is Empty")
