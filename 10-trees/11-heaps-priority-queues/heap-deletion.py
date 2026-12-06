
import heapq

heap = []

n = int(input())

for i in range(n):
    value = int(input())
    heapq.heappush(heap, value)

print("Before Deletion:", heap)

if heap:
    removed = heapq.heappop(heap)
    print("Deleted Element:", removed)

print("After Deletion:", heap)
