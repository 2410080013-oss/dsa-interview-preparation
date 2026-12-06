
from collections import deque

queue = deque()

n = int(input())

for i in range(n):
    value = int(input())
    queue.append(value)

print("Queue:", list(queue))

value = int(input())
queue.append(value)

print("After Enqueue:", list(queue))

if queue:
    queue.popleft()

print("After Dequeue:", list(queue))

if queue:
    print("Front Element:", queue[0])
else:
    print("Queue is Empty")
