
import heapq

priority_queue = []

n = int(input())

for i in range(n):
    value = int(input())
    heapq.heappush(priority_queue, value)

print("Priority Queue:", priority_queue)

print("Elements by Priority:")

while priority_queue:
    print(heapq.heappop(priority_queue))
