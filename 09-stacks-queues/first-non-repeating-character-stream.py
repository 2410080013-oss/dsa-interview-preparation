
from collections import deque

s = input()

queue = deque()
frequency = {}

for char in s:

    frequency[char] = frequency.get(char, 0) + 1

    queue.append(char)

    while queue and frequency[queue[0]] > 1:
        queue.popleft()

    if queue:
        print(queue[0], end=" ")
    else:
        print(-1, end=" ")
